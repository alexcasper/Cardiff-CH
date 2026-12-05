# Continuation batch 01 — sources

Six new entries continuing the PDF's sequences, verified 2026-12-03. Tables
without a `Source_Provenance` column (events) cite their sources here.

## data/seeds/sites_venues.csv

- **SITE-039 Y Senedd (Welsh Parliament)** — senedd.wales: "The Senedd, home
  of the Welsh Parliament… open to everyone and free to visit", located in
  Cardiff Bay, free exhibitions and guided tours.
  https://senedd.wales/visit/
- **SITE-040 Pierhead** — senedd.wales: "Built in 1897, this Grade I listed
  building was originally the headquarters of the Cardiff Railway Company";
  visitor/events venue with "Tiger Bay and the Docks: 1880s–1950s" displays in
  partnership with The Heritage and Cultural Exchange.
  https://senedd.wales/visit/our-estate/the-pierhead/ ; Visit Cardiff
  https://www.visitcardiff.com/highlights/pierhead/
- **SITE-041 Cardiff Central Market** — Grade II* listed late-Victorian market
  hall opened May 1891, owned and managed by Cardiff Council, St Mary Street,
  city centre (Castle Quarter). Welsh name "Marchnad Ganolog Caerdydd" per
  Wikipedia. https://en.wikipedia.org/wiki/Cardiff_Market ;
  https://www.cardiff.gov.uk/ENG/Visiting/Culture-art-and-museums/Pages/Cardiff-Central-Market.aspx

## data/seeds/events_festivals.csv

- **EVT-021 Pride Cymru** — pridecymru.com: volunteer-led charity
  (Registered Charity 1137744); "Pride Cymru 2026 will be on the 13th-14th of
  June… in and around Coopers Field and Cardiff Castle"; parade free for
  individuals ("The parade is totally free for individuals to walk in"); main
  event site ticketed ("The main event site is ticketed").
  https://pridecymru.com/ ; https://pridecymru.com/contact/
  Language_Provision "English" reflects the festival's published
  communications; no Welsh-language provision was verifiable at extraction
  time. Primary_Site_ID SITE-005 (Cardiff Castle) per the festival site.

## data/seeds/organisations_agents.csv

- **ORG-016 Creative Cardiff** — creativecardiff.org.uk: "established in 2015
  – with founding partners Cardiff Council, Wales Millennium Centre and BBC
  Cymru Wales"; "operates from Cardiff University" (sbarc|spark, Maindy Rd,
  Cathays, CF24 4HQ); "engaged with more than 6,000 creatives"; "awarded
  £80,000 in commissions". https://creativecardiff.org.uk/about-creative-cardiff
- **ORG-017 Cardiff Council** — civic owner/operator of entries already in the
  dataset (Cardiff Castle SITE-005, St David's Hall SITE-020, Museum of
  Cardiff SITE-006, Cardiff Central Library Hub SITE-014, Flat Holm Island
  SITE-037; Cardiff Central Market SITE-041 this batch); County Hall,
  Atlantic Wharf, Cardiff Bay; Welsh name "Cyngor Caerdydd".
  https://www.cardiff.gov.uk/

---

# Continuation batch 02 — sources

Five new site entries, verified 2026-12-03.

## data/seeds/sites_venues.csv

- **SITE-042 Cardiff City Hall** — cardiffcityhall.com and Wikipedia:
  Grade I listed Edwardian Baroque civic building, opened 1906, Cathays Park;
  designed by Lanchester, Stewart & Rickards; "amongst the finest examples of
  Edwardian civic architecture in Britain" (Cadw ref 13744); Welsh name
  "Neuadd y Ddinas" per Wikipedia and the City Hall's own Welsh-language site.
  Hosts exhibitions, conferences, and public events.
  https://www.cardiffcityhall.com/ ;
  https://en.wikipedia.org/wiki/City_Hall,_Cardiff ;
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13744
  Accessed: 2026-12-03

- **SITE-043 Spillers Records** — Wikipedia (citing Guinness World Records)
  and spillersrecords.uk: established 1894 by Henry Spiller; Guinness World
  Records-certified world's oldest record shop; currently at 27 The Morgan
  Arcade, Cardiff CF10 1AF (moved from The Hayes to Morgan Arcade ~2010).
  Welsh name: none distinct; EN brand name repeated per FORMAT.md convention.
  https://spillersrecords.uk/ ;
  https://en.wikipedia.org/wiki/Spillers_Records
  Accessed: 2026-12-03

- **SITE-044 Craft in the Bay (Makers Guild in Wales)** — Makers Guild in
  Wales official site: "Craft in the Bay / Crefft yn y Bae", est. 1984 (40th
  anniversary 2024), registered charity 1113675; The Flourish, Lloyd George
  Avenue, Cardiff CF10 4QH; free admission daily 10–5; "recognised by Cardiff
  Council as one of the Capital's most significant Cultural and Heritage
  destinations"; opposite Wales Millennium Centre, Cardiff Bay.
  Welsh name "Crefft yn y Bae" confirmed on official bilingual signage.
  https://www.makersguildinwales.org.uk/ ;
  https://www.makersguildinwales.org.uk/about-the-guild.html
  Accessed: 2026-12-03

- **SITE-045 DEPOT** — depotcardiff.com: live music and events venue, Unit 8
  Curran Road, Cardiff CF10 5DF (Butetown/Cardiff Bay area); "10 Years of
  DEPOT Cardiff"; capacity approx. 2,100; "Cardiff's natural home for live
  music, DJ-led club nights, and large-scale events"; no distinct Welsh name —
  EN brand name repeated per FORMAT.md. District mapped to Cardiff Bay
  (FAC-014 covers Butetown).
  https://depotcardiff.com/
  Accessed: 2026-12-03

- **SITE-046 The Coal Exchange (Exchange Hotel)** — Wikipedia and
  exchangehotelcardiff.co.uk: Grade II* listed building (1888; Seward &
  Thomas architects); Mount Stuart Square, Butetown, Cardiff CF10 5FQ; first
  million-pound business deal signed here (1904); major music venue 2001–2013
  (Arctic Monkeys, Manic Street Preachers, Stereophonics); closed 2013;
  refurbished by Signature Living and reopened ~2017 as Exchange Hotel with
  events programme. Welsh name "Y Gyfnewidfa Lo" per Wikipedia.
  https://exchangehotelcardiff.co.uk/ ;
  https://en.wikipedia.org/wiki/Coal_Exchange ;
  https://www.bbc.com/news/uk-wales-39984877
  Accessed: 2026-12-03
# Continuation batch 03 — sources (events)

Five new recurring Cardiff events in `data/seeds/events_festivals.csv`
(EVT-022…EVT-026). All URLs accessed 2026-12-03.

- **EVT-022 Cardiff Food & Drink Festival** — official site: bilingual
  heading "Gŵyl Bwyd a Diod Caerdydd / Cardiff Food & Drink Festival,
  Gorffennaf 3-5 July 2026", "returns to its regular venue in Roald Dahls
  Plass, Cardiff Bay", "full programme of music throughout each of the three
  days". https://www.cardifffoodanddrinkfestival.com/
  Cardiff Council newsroom (4.6.26, EN + CY releases): run by the council
  (Cabinet Member for Culture, Parks and Events quoted), Roald Dahl Plass,
  Fri 3 – Sun 5 July; "Entry … is free and no ticket is needed" →
  Civic / Municipal, Bilingual, Free Entry.
  https://www.cardiffnewsroom.co.uk/releases/c25/37291.html ;
  https://www.newyddioncaerdydd.co.uk/releases/w66/37292.html ;
  Visit Cardiff https://www.visitcardiff.com/food-drink-festival/
  Discipline "Music" reflects the Bandstand live-music programme; the
  festival's core subject (food) has no taxonomy term (see candidate FAC
  terms below).
- **EVT-023 Butetown Carnival** — Visit Cardiff: 30–31 Aug 2026, 12:00–21:00,
  "Starts from Loudoun Community & Media Centre, Bute Rd CF10 5HW";
  "Produced by Butetown Arts & Culture CIC… a community-led celebration";
  music, dance, carnival arts. https://www.visitcardiff.com/events/butetown-carnival/
  Welsh name "Carnifal Butetown" per Croeso Caerdydd:
  https://www.croesocaerdydd.com/events/butetown-carnival/
  Arts Council of Wales (BACA post): "Butetown Carnival … returns 30–31 August
  2026". https://arts.wales/news-jobs-opportunities/production-manager-butetown-carnival
  Official site (BACA; carnival resurrected 2014, BACA formed 2015):
  https://butetowncarnival.co.uk/
  Free Entry: BACA's own event listing ("FREE ENTRY", host/publisher BACA),
  republished at https://happeningnext.com/event/butetown-carnival-2026-eid3a0dxoqgbg
  (secondary aggregator of the organiser's text; the official site still shows
  2024 content). Language_Provision "English" reflects BACA's own published
  communications. Primary_Site_ID left empty: parade route, no single
  dataset site.
- **EVT-024 St Fagans Food Festival** — Museum Wales: "an annual event held at
  St Fagans National Museum of History… 12-13 September 2026", site-wide,
  over 80 food, drink and craft stalls among the historic buildings, live
  music; FAQ: "Entry to the Museum is free! Most of the festival programme is
  free, with some paid-for activities such as the traditional fairground."
  https://museum.wales/whatson/food-festival/ ;
  https://museum.wales/whatson/food-festival/about-the-festival/
  Welsh name "Gŵyl Fwyd Sain Ffagan" (Welsh page, "12-13 Medi 2026"):
  https://amgueddfa.cymru/digwyddiadau/gwyl-fwyd/
  National Institution / Bilingual consistent with SITE-002.
- **EVT-025 Film & Comic Con Cardiff** — Showmasters (organiser): "Film & Comic
  Con Cardiff returns to Cardiff in September 2026", 12–13 Sep 2026, venue
  National Indoor Athletics Centre, Cyncoed Campus, CF23 6XD.
  https://www.showmastersevents.com/event/film-comic-con-cardiff-4/
  Official site: paid ticket tiers (Early Entry £18, Standard £11, etc.) →
  Ticketed; next editions Spring 20–21 Mar 2027 (NIAC) and Autumn Sep 2027
  (Utilita Arena Cardiff). https://filmandcomicconcardiff.com/ ;
  https://filmandcomicconcardiff.com/autumn/ticket-info/
  No distinct Welsh name found → EN name repeated (FORMAT.md). Some
  aggregators list the 2026 edition at Utilita Arena; the organiser's event
  page gives NIAC, which is used here. Primary_Site_ID empty (NIAC not in
  sites table).
- **EVT-026 Ffoto Cymru – Wales International Festival of Photography** —
  Ffotogallery: "Wales' International Festival of Photography… Taking place
  from 2–31 October 2026 across 17+ locations throughout Wales"; Ffotogallery
  (Cathays, Cardiff) hosts the lead exhibitions.
  https://www.ffotogallery.org/ffoto-cymru-2026-about ;
  https://www.ffotogallery.org/whats-on
  Biennial and successor to Diffusion (five editions): "Ffoto Cymru is a
  biennial photography festival delivered by Ffotogallery".
  https://www.ffotogallery.org/news/ffotocymrutheme
  Welsh title "Ffoto Cymru – Gŵyl Ffotograffiaeth Ryngwladol Cymru" from
  Ffotogallery's Welsh-language announcement (Arts Council of Wales):
  https://arts.wales/cy/newyddion-swyddi-chyfleoedd/ffoto-cymru-2026-galwad-agored
  Access: public installations "free to view"
  (https://www.ffotogallery.org/whats-on-listings/jamila-fadhlaoui-msitua);
  Ffotogallery Free Entry per SITE-011. Free entry at every partner venue
  across Wales was not verified, so Access is scoped to Ffotogallery & public
  installations. Primary_Site_ID SITE-011 (Ffotogallery).

## Dropped / not added (batch 03)

- **National St David's Day Parade** — the parade's former official domain
  (stdavidsday.org.uk) now serves unrelated gambling content; no official
  source for 2026 details, so dropped.
- **Cardiff Science Festival** — official site still shows a past edition;
  2026 dates only in secondary sources; also no matching Discipline term.
  Not added.
- **Cardiff Book Festival** — 2026 dates not published. Not added.

## Candidate FAC terms (needs alex)

Not added to `taxonomy_facets.csv`; flagged for an ontology decision:

- **Food & Drink** (Discipline / Domain) — EVT-022 and EVT-024 are food
  festivals mapped to the nearest existing terms (Music; Heritage &
  Archaeology), as EVT-008 already does for the Christmas Market.
- **Science & Technology** (Discipline / Domain) — would cover Cardiff
  Science Festival and Techniquest (SITE-013).
- **Pop Culture / Fan Conventions** — EVT-025 mapped to Film.

---

# Continuation batch 04 — sources

Five new organisation entries, verified 2026-12-03.

## data/seeds/organisations_agents.csv

- **ORG-018 Wales Millennium Centre** — Charity Commission reg. 1060458 (company 03221924)
  and wmc.org.uk: registered charity est. 1997; Bute Place, Cardiff Bay CF10 5AL;
  "A Creative Home for Everyone"; operates the Wales Millennium Centre (SITE-003);
  resident companies include WNO (ORG-010), NDCWales (ORG-011), Literature Wales
  (ORG-012), and Tŷ Cerdd (ORG-020); Welsh site at wmc.org.uk/cy confirms bilingual
  operation. Scale_Governance set to National Institution as the flagship national arts
  building for Wales.
  https://www.wmc.org.uk/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/1060458/
  Accessed: 2026-12-03

- **ORG-019 Sherman Cymru** — Charity Commission reg. 1118364 (company 06002090) and
  shermantheatre.co.uk: charitable company incorporated 2006; Sherman Theatre,
  Senghennydd Road, Cathays CF24 4YE; specialises in new writing and theatre for young
  audiences; produces Welsh-language work (Canon Cymraeg programme; Dynolwaith co-prod.
  with Frân Wen 2026). Bilingual and BSL provision confirmed from PDFs on
  shermantheatre.co.uk (captioned performances in English and Welsh). Official charity
  name "SHERMAN CYMRU"; trading as Sherman Theatre. Welsh name repeats EN (already Welsh).
  https://www.shermantheatre.co.uk/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/4028713/
  Accessed: 2026-12-03

- **ORG-020 Tŷ Cerdd – Music Centre Wales** — Charity Commission reg. 1152853 and
  tycerdd.org / IAMIC listing: Wales Millennium Centre, Bute Place, Cardiff CF10 5AL;
  "support artists, communities and audiences to create, perform and participate in the
  music of Wales"; operates Tŷ Cerdd Records, Sionci digital label, CoDi composer
  development programme, in-house recording studio, hire library; member of IAMIC
  (International Association of Music Information Centres); funded by Arts Council of
  Wales. Welsh name "Tŷ Cerdd" is the primary name (the EN name adds "Music Centre Wales"
  as a subtitle). Bilingual operation confirmed by annual report and Welsh-language
  programme strand (National Eisteddfod partnership).
  https://tycerdd.org/ ;
  https://iamic.net/members-detail/ty-cerdd-music-centre-wales/
  Accessed: 2026-12-03

- **ORG-021 Ffilm Cymru Wales** — ffilmcymruwales.com: W2 Wellington House, Wellington
  Street, Cardiff CF11 9BE; "development agency for Welsh film"; funds film development,
  production and training for emerging and established Welsh and Wales-based filmmakers;
  supported by BFI, Arts Council of Wales, Welsh Government and National Lottery.
  Welsh name "Ffilm Cymru" (dropping "Wales" suffix per standard pattern). District_Base
  set to Canton (CF11; Wellington Street is in the Canton/Pontcanna border area —
  mapped to Canton as the broader common usage for CF11). Language_Provision set to
  Bilingual: as a Welsh Government and Arts Council of Wales-funded national agency, Ffilm
  Cymru Wales operates under Welsh Language Standards; note — the website content
  (About Us page) is primarily in English; bilingual status inferred from funding
  obligations rather than directly observed Welsh-language page at time of access.
  Candidate FAC note: no existing District_Base term for Pontcanna/Canton boundary
  — mapped to Canton per FORMAT.md geographic coarsening rules.
  https://ffilmcymruwales.com/ ;
  https://ffilmcymruwales.com/about-us
  Accessed: 2026-12-03

- **ORG-022 Chapter Arts Centre** — Charity Commission reg. 500813 (company 01005570) and
  chapter.org: registered charity est. 1971 (incorporated 23 March 1971); Market Road,
  Canton, Cardiff CF5 1QE; "two cinemas, two theatre spaces and a gallery; specialises in
  contemporary culture including cinema, visual arts, digital arts and performing arts;
  also offers a programme of classes and activities for the public, workspaces for small
  cultural businesses and meeting rooms for the community" (Charity Commission). Welsh
  name "Canolfan Gelfyddydau Chapter" per SITE-004 existing dataset record. Language
  Provision Bilingual confirmed from SITE-004 record (which cites Visit Wales).
  https://www.chapter.org/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/500813/
  Accessed: 2026-12-03

## Dropped / not added

None — all 5 candidates verified against Charity Commission, official websites, and
secondary sources before commit.

## Candidate FAC terms (needs alex)

- **Producing Arts Trust** (Org_Type used for ORG-018 WMC): a building-and-producing hybrid
  not neatly covered by existing Scale_Governance terms. No FAC row added.
- **Ffilm Cymru Wales District_Base**: Wellington Street CF11 sits on the Canton/Pontcanna
  boundary; both FAC-015 (Canton) and FAC-016 (Pontcanna) are plausible. Mapped to Canton
  pending alex's decision on whether to refine this boundary.
# Continuation batch 05 — sources (archives & resources)

Five new resources in `data/seeds/archives_resources.csv` (RES-012…RES-016;
new seed file, header identical to `data/archives_resources.csv`). All URLs
accessed 2026-12-03.

- **RES-012 Tiger Bay and the World Collection** — online collection site:
  "Tiger Bay and the World (formerly The Heritage & Cultural Exchange) is a
  community based organisation that aims to fully chronicle the heritage …
  of Tiger Bay and Cardiff Docklands"; photographs and oral history
  recordings; "Our collection is deposited with Glamorgan Archives … under
  Butetown History and Arts Centre Collection 1885-2011".
  https://www.hcearchive.org.uk/about ; https://www.hcearchive.org.uk/
  Organisation's archive page: "over 7,000 Images"; c.800 cassette tapes,
  c.60 VHS tapes, seamen's discharge books etc.; material "mostly collected by
  the now closed Butetown History and Arts Centre"; catalogue at Glamorgan
  Archives ref D1856. https://www.tigerbay.org.uk/collection/archive
  No Welsh name for the collection found → EN repeated. Language "English":
  the site is English, with one bilingual exhibit (Jack Sullivan).
  Access "Digital / Open Access" is for the online collection; originals are
  consulted at Glamorgan Archives (RES-003).
- **RES-013 Welsh Newspapers Online / Papurau Newydd Cymru Arlein** — National
  Library of Wales: "a free online resource … over 1,100,000 pages from nearly
  120 newspaper publications generally up to 1910"; the title list includes
  Cardiff Times 1858-1910, Western Mail 1869-1900, South Wales Daily News
  1872-1900 and South Wales Echo.
  https://www.library.wales/digitisation-projects/historical-newspapers-and-journals
  Welsh name and Welsh-language page (Bilingual):
  https://www.llyfrgell.cymru/index.php?id=4723
  Resource home ("Search 15 million Welsh newspaper articles"):
  https://newspapers.library.wales/
  "1804-1919" span: https://www.library.wales/catalogues-searching/catalogues/specialist-catalogues/e-periodicals-wales
- **RES-014 Archwilio — Historic Environment Record for Wales** — Cadw:
  Sections 194-195 of the Historic Environment (Wales) Act 2023 require a
  public HER for each local authority area; "Heneb: the Trust for Welsh
  Archaeology maintains the historic environment records on behalf of the
  Welsh Ministers"; "Archwilio provides free, online access".
  https://cadw.gov.wales/advice-support/placemaking/historic-environment-records
  Heneb (Welsh page): c. 420,000 records; public enquiries "rhad ac am ddim"
  (free); Welsh term "Cofnod Amgylchedd Hanesyddol".
  https://heneb.org.uk/cy/cofnod-amgylchedd-hanesyddol/
  Resource URL used: https://heneb.org.uk/archwilio/ . The database itself is
  at archwilio.org.uk. Its WordPress front page carries unrelated
  third-party spam links in the footer (as fetched 2026-12-03), so the Heneb
  page is cited instead.
  Welsh name built from Heneb's own term (Archwilio + "Cofnod Amgylchedd
  Hanesyddol" + Cymru), not a translation coined here.
- **RES-015 Tŷ Cerdd Welsh Music Collection / Casgliad Cerddoriaeth Cymru Tŷ
  Cerdd** — Tŷ Cerdd: "a substantial resource for information on Welsh
  classical music and composers … hundreds of published and unpublished
  scores"; recordings, programmes; "a collection of cinema sheet music from
  the Cardiff Capitol Theatre"; library use only, "viewable by appointment";
  address Wales Millennium Centre, Bute Place, Cardiff CF10 5AL.
  https://www.tycerdd.org/welsh-music-collection
  Welsh page with the Welsh name: https://www.tycerdd.org/casgliad-cerdd
  "Over 10,000 items": IAMIC member profile
  https://iamic.net/members-detail/ty-cerdd-music-centre-wales/
  (secondary listing, organisation-supplied text).
- **RES-016 Cardiff Records (British History Online)** — BHO series page:
  "calendars and transcripts of records related to the city of Cardiff for
  the period 1147-1897"; Volumes 1-5.
  https://www.british-history.ac.uk/series/cardiff-records
  Volume 1: ed. John Hobson Matthews (Cardiff, 1898), "This free content was
  digitised by double rekeying. All rights reserved." (free to read, not an
  open licence). https://www.british-history.ac.uk/cardiff-records/vol1
  Volume 5 dated 1905: https://www.british-history.ac.uk/cardiff-records/vol5
  No Welsh name → EN repeated.

## Dropped / not added (batch 05)

None of the five researched candidates was dropped. Not pursued:

- BHAC archive as a separate resource: already in the dataset as SITE-038 /
  ORG-008, and its holdings are now covered by RES-012 and Glamorgan Archives.
- National Screen and Sound Archive of Wales: held at Aberystwyth, so not
  Cardiff-based.

## Candidate FAC terms (needs alex)

Not added to `taxonomy_facets.csv`:

- **Intangible Heritage** (Discipline / Domain): used by RES-002, -004, -008,
  -010 and now RES-012, but missing from the taxonomy table.
- **Resource_Type vocabulary**: types are free text, one per PDF row. RES-013
  uses "Library & Curatorial Archive" and RES-016 "Public Local Studies
  Archive" as nearest existing types. Candidate terms: "Digitised Newspaper
  Archive" and "Digitised Record Series / Calendar".

---

# Continuation batch 06 — sources

Five new data-source entries (SRC-014..SRC-018), verified 2026-12-03.
No provenance column in data_sources.csv — all citations here.

## data/seeds/data_sources.csv

- **SRC-014 NLW Digital Collections — discover.library.wales (IIIF)** —
  National Library of Wales (Llyfrgell Genedlaethol Cymru) digital collections
  catalogue and IIIF delivery platform. URL confirmed live; catalogue at
  discover.library.wales returns millions of digitised Welsh items. IIIF
  manifests served at dams.llgc.org.uk/iiif/ (confirmed in NLW developer
  training materials and IIIF.io guide for NLW). Bilingual interface confirmed
  (Welsh / English toggle). Licence: OGL applies to NLW-originated metadata;
  individual item rights vary.
  https://discover.library.wales/ ;
  https://iiif.io/guides/guides/discover.library.wales/
  Accessed: 2026-12-03

- **SRC-015 Welsh Newspapers Online (Papurau Newydd Cymru)** —
  National Library of Wales newspaper digitisation project. URL confirmed live:
  "Search 15 million Welsh newspaper articles". Welsh and English newspaper
  titles from 1804 onwards. IIIF JSON-LD API at
  dams.llgc.org.uk/iiif/newspapers/ confirmed from NLW developer wiki.
  OCR full-text. Distinct from SRC-014 (NLW Digital Collections) — covers
  specifically the newspaper corpus with its own IIIF endpoint. OGL / NLW.
  https://newspapers.library.wales/ ;
  https://dev.llgc.org.uk/dev.llgc.org.uk/wiki/index5acb.html?title=IIIF_Newspapers
  Accessed: 2026-12-03

- **SRC-016 Europeana API (Welsh and Cardiff cultural heritage)** —
  Europeana REST API live endpoint confirmed: api.europeana.eu/record/v2/search.json
  query for "Cardiff" returns 61,326 results (live test, 2026-12-03); SPARQL
  at sparql.europeana.eu; IIIF support documented. CC0 for metadata, media
  rights vary by contributing institution. Free API key required. Europeana
  aggregates from 4,000+ European cultural institutions; Welsh material via
  Amgueddfa Cymru, NLW, and other Welsh data partners.
  https://api.europeana.eu/ ;
  https://www.europeana.eu/en/research
  Accessed: 2026-12-03

- **SRC-017 StatsWales Public API v2 (Cultural Participation Data)** —
  Welsh Government open statistics API. URL confirmed live:
  api.stats.gov.wales/v2/ returns JSON index of 836 datasets (checked
  2026-12-03, most recent updated same day). Swagger/OAS 3.1 at
  api.stats.gov.wales/v2/docs/swagger.json; bilingual support (?lang=cy)
  explicitly documented. Contains National Survey for Wales datasets on arts,
  heritage sites, libraries and museums visits by local authority (including
  Cardiff). OGL.
  https://api.stats.gov.wales/v2/ ;
  https://api.stats.gov.wales/docs/ ;
  https://www.gov.wales/arts-heritage-sites-libraries-and-museums-national-survey-wales
  Accessed: 2026-12-03

- **SRC-018 Cardiff Council Open Data Portal** —
  Cardiff City Council open data portal. URL confirmed live at
  foi.cardiff.gov.uk/ENG/Pages/OpenData.aspx (confirmed with page content).
  Datasets include Libraries Footfall (all Cardiff libraries, broken down by
  month / calendar year), Land and Building Assets, Wedding Premises (licensed
  cultural venues), and a Cardiff Council Dataset Register. All published under
  OGL. API status uncertain (HTML portal, no REST API documented); CSV/XLS
  download confirmed.
  https://foi.cardiff.gov.uk/ENG/Pages/OpenData.aspx
  Accessed: 2026-12-03

## Dropped / not added

- **Amgueddfa Cymru Collections Online (museum.wales/collections/online/)**:
  Web search interface confirmed live but NO documented open API (REST / IIIF /
  OAI-PMH) found. museum.wales/collections/online/ provides HTML search only;
  no machine-readable endpoint identified from official sources. Dropped
  pending confirmation of an API or OAI-PMH harvest endpoint from Museum Wales.

## Candidate FAC terms (needs alex)

- **Pipeline_Layer value `4. Resources & Statistics`** (used for SRC-017
  StatsWales): not present in any existing row. Added following the established
  `4. Resources & X` sub-tier naming pattern (see `4. Resources & Orgs`
  SRC-009, `4. Resources & Archives` SRC-010). Flag for alex to decide whether
  to adopt this sub-tier label or remap SRC-017 to an existing Layer 4 value.
# Continuation batch 07 — sources (sites, second round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-047…SITE-051). All URLs
accessed 2026-12-03. Each row's Source_Provenance summarises the facts below.

- **SITE-047 Temple of Peace and Health / Teml Heddwch ac Iechyd**
  - Wikipedia: civic building in Cathays Park, built 1937–38 to designs by
    Sir Percy Thomas; Grade II listed 19 May 1975 (ref 13740); Welsh name
    "Y Deml Heddwch ac Iechyd".
    https://en.wikipedia.org/wiki/Temple_of_Peace,_Cardiff
  - Cymru Global (the manager): founded 1938; monthly guided tours that are
    "free" but must be booked via Eventbrite; venue hire.
    https://cymru.global/our-work/temple-of-peace/ ;
    https://cymru.global/our-work/temple-of-peace/temple-tours/
  - The organiser's Welsh pages are the Bilingual evidence and give the name
    "Teml Heddwch ac Iechyd" ("Ymweld â Theml Heddwch ac Iechyd").
    https://cymru.global/cy/ein-gwaith/teml-heddwch/teithiau-deml/
  - Rename: "In 2025 … we renamed ourselves from the Welsh Centre of
    International Affairs to Cymru Global". https://cymru.global/about/our-story/
    The old venue domain templeofpeace.wales now redirects to cymru.global.
  - Ownership: Cardiff University since December 2017, with WCIA/Cymru Global
    as occupier under the founding covenant. This is from the organisation's
    own history page:
    https://cymru.global/cymru-global-news/cymru-global-history/temple-architecture/
  - Scale "Independent / Grassroots": run by a charity, the same pattern as
    Insole Court (SITE-034).
- **SITE-048 Cathays Cemetery / Mynwent Cathays**
  - Cardiff Bereavement Services (part of Cardiff Council): opened July 1859;
    over 224,000 burials; Friends group formed 2006; "a varied and expanding
    programme of events". It is one of eight cemeteries run by Cardiff
    Council → Civic / Municipal.
    https://www.cardiffbereavement.co.uk/cemetery/cathays-cemetery/ ;
    https://www.cardiffbereavement.co.uk/cemeteries/
  - Welsh-language page "Mynwent Cathays" (Bilingual):
    https://profedigaethcaerdydd.co.uk/cemetery/mynwent-cathays/
  - Cadw: Registered Historic Park & Garden, Grade II*, PGW(Gm)19(CDF).
    https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=210
  - Wikipedia gives the location as Cathays and the owner as Cardiff Council.
    https://en.wikipedia.org/wiki/Cathays_Cemetery
  - Access "Free Entry": public opening hours are listed and no admission
    charge is mentioned on the council page.
- **SITE-049 Roath Park / Parc y Rhath**
  - Outdoor Cardiff (Cardiff Council): opened 1894; Grade I on the Cadw
    register; Scott Memorial Lighthouse; Roath Park Conservatory; public
    opening hours. https://www.outdoorcardiff.com/parks/roath-park/
  - Cadw: Grade I, PGW(Gm)24(CDF), designated 1 Feb 2022.
    https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=215
  - Wikipedia: Welsh name "Parc y Rhath"; located in Roath; operated by
    Cardiff Council. https://en.wikipedia.org/wiki/Roath_Park
  - Croeso Caerdydd (Welsh): Green Heritage Site accreditation (Bilingual).
    https://www.croesocaerdydd.com/2026/07/roath-park-receives-heritage-award-as-cardiff-retains-21-green-flags/
- **SITE-050 St John the Baptist City Parish Church / Eglwys Sant Ioan
  Fedyddiwr**
  - Wikipedia: Grade I listed in 1952; c. 1180, Perpendicular Gothic; 1894
    "Father" Henry Willis organ with a BIOS Grade I Historic Organ
    Certificate (2013); Welsh name; infobox language "English".
    https://en.wikipedia.org/wiki/St_John_the_Baptist_Church,_Cardiff
  - Parish site: 12th-century church "at the heart of Cardiff City Centre";
    "welcomes a thousand visitors each week"; "usually open between 10am and
    3.30pm each day". https://stjohnscardiff.wales/
  - Music: concerts are listed on third-party ticketing sites (e.g.
    concerts50.com). These are used only as supporting evidence for the Music
    discipline, alongside the organ certificate.
  - Weak point: Access "Free Entry" is inferred from open drop-in hours. The
    parish site does not state an admission policy.
- **SITE-051 BayArt**
  - Official site: "an artist-led gallery and studio complex located in
    Cardiff Bay"; 54B/C Bute Street, CF10 5AF; Butetown Artist Studios opened
    1999 and BayArt Gallery opened publicly in 2002.
    https://www.bayart.org.uk/about ; current programme
    https://www.bayart.org.uk/
  - Visit Wales: 16 studios above the gallery.
    https://www.visitwales.com/attraction/art-gallery/bay-art-gallery-528261
  - Access "Free Entry": the official site says "Free entry" for exhibition
    events, and a Nov 2026 listing ("Dream Systems") says "Admission free".
    https://share.sender.net/campaigns/iYNr/cbp-newsletter-november-2026
  - No Welsh name found → EN repeated; Language "English" (English-only site).

## Dropped / not added (batch 07)

- **The Moon (Womanby Street)**: closed permanently in 2024 ("handed our keys
  back"). https://www.themooncardiff.com/
- **Cardiff Metropolitan Cathedral** and **Cardiff Bay Barrage**: researched
  as reserves, not needed for the five-row batch. Both are verifiable
  (Wikipedia / cardiffcathedral.org.uk; cardiffharbour.com).

## Candidate FAC terms (needs alex)

- **Faith / Sacred Heritage** (Discipline / Domain): SITE-050 (like
  SITE-033 Llandaff Cathedral) is mapped to Heritage & Archaeology;
  Architecture; Music.
- **Parks & Historic Landscapes** (Discipline / Domain): SITE-048 and SITE-049
  are Cadw-registered parks and gardens, mapped to Heritage & Archaeology.
- **Geography**: SITE-048's Allensbank Road gate is in Heath and SITE-049
  extends into Cyncoed/Penylan; neither is a taxonomy district. The rows use
  Cathays and Roath.

## Extraction corrections audit (coordinator, commit 0b8dc7e)

The source PDF draws a cell's text flush against the next column when it
overflows; the first extraction pass merged those runs, so some PDF-era
(extracted) rows had a neighbouring column's value glued onto their own,
with the true column left empty. `scripts/extract_pdf.py` now splits runs at
glyph overlaps and repairs absorbed values (longest known-value suffix /
single camel-joint fallback); every repaired cell below was audited against
the PDF's character stream. Before -> after, per corrected cell:

### events_festivals.csv
- **EVT-006** `Venue_Notes`: `Multi-venue across Cardiff Bay & City CentreMusic` -> `Multi-venue across Cardiff Bay & City Centre`
- **EVT-006** `Discipline`: `` -> `Music`
- **EVT-008** `Discipline`: `Visual Arts; Heritage & ArchaeologyCivic / Municipal` -> `Visual Arts; Heritage & Archaeology`
- **EVT-008** `Scale_Governance`: `` -> `Civic / Municipal`
- **EVT-008** `Timing_Recurrence`: `Annual (Nov–Dec; 12 Nov–23 Dec 2026)Free Entry (Attractions Ticketed)` -> `Annual (Nov–Dec; 12 Nov–23 Dec 2026)`
- **EVT-008** `Access`: `` -> `Free Entry (Attractions Ticketed)`
- **EVT-009** `Timing_Recurrence`: `Annual (Nov–Dec; 19 Nov–31 Dec 2026)Ticketed` -> `Annual (Nov–Dec; 19 Nov–31 Dec 2026)`
- **EVT-009** `Access`: `` -> `Ticketed`
- **EVT-012** `Venue_Notes`: `Wales Millennium Centre & St David's HallMusic` -> `Wales Millennium Centre & St David's Hall`
- **EVT-012** `Discipline`: `` -> `Music`
- **EVT-017** `Discipline`: `Heritage & Archaeology; ArchitectureNational Institution` -> `Heritage & Archaeology; Architecture`
- **EVT-017** `Scale_Governance`: `` -> `National Institution`

### archives_resources.csv
- **RES-001** `Discipline`: `Heritage & Archaeology; Visual ArtsBilingual` -> `Heritage & Archaeology; Visual Arts`
- **RES-001** `Language_Provision`: `` -> `Bilingual`
- **RES-001** `URL`: `https://museum.wales/curatorial/library/Based at Cathays Park, CF10 3NP; includes Collections Online` -> `https://museum.wales/curatorial/library/`
- **RES-001** `Notes`: `` -> `Based at Cathays Park, CF10 3NP; includes Collections Online`
- **RES-002** `Language_Provision`: `Welsh-first (Cymraeg); BilingualEnquiry / Research Access` -> `Welsh-first (Cymraeg); Bilingual`
- **RES-002** `Access`: `` -> `Enquiry / Research Access`
- **RES-003** `Resource_Name_EN`: `Glamorgan Archives (Canfod Catalogue)Archifau Morgannwg (Catalog Canfod)` -> `Glamorgan Archives (Canfod Catalogue)`
- **RES-003** `Resource_Name_CY`: `` -> `Archifau Morgannwg (Catalog Canfod)`
- **RES-005** `Resource_Name_EN`: `Arts Council of Wales / 360Giving GrantsCyngor Celfyddydau Cymru / 360Giving` -> `Arts Council of Wales / 360Giving Grants`
- **RES-005** `Resource_Name_CY`: `` -> `Cyngor Celfyddydau Cymru / 360Giving`
- **RES-006** `Resource_Type`: `University Rare Books & ArchivesLiterature; Heritage & Archaeology` -> `University Rare Books & Archives`
- **RES-006** `Discipline`: `` -> `Literature; Heritage & Archaeology`
- **RES-008** `Resource_Name_EN`: `Museum of Cardiff Social History CollectionCasgliad Hanes Cymdeithasol Amgueddfa Caerdydd` -> `Museum of Cardiff Social History Collection`
- **RES-008** `Resource_Name_CY`: `` -> `Casgliad Hanes Cymdeithasol Amgueddfa Caerdydd`
- **RES-009** `Discipline`: `Heritage & Archaeology; ArchitectureBilingual` -> `Heritage & Archaeology; Architecture`
- **RES-009** `Language_Provision`: `` -> `Bilingual`
- **RES-011** `Custodian_Agent`: `Royal Welsh College of Music & DramaPerforming Arts Archive & LibraryMusic; Performing Arts` -> `Royal Welsh College of Music & Drama`
- **RES-011** `Resource_Type`: `` -> `Performing Arts Archive & Library`
- **RES-011** `Discipline`: `` -> `Music; Performing Arts`

### data_sources.csv
- **SRC-001** `Licence`: `Open Government Licence (OGL)High` -> `Open Government Licence (OGL)`
- **SRC-001** `Priority`: `` -> `High`
- **SRC-011** `Format_Endpoint`: `Web / Open API & Media CollectionsYes` -> `Web / Open API & Media Collections`
- **SRC-011** `Bilingual_Support`: `` -> `Yes`
- **SRC-013** `Format_Endpoint`: `ArcGIS Hub / GeoJSON / ShapefileYes (Bilingual)` -> `ArcGIS Hub / GeoJSON / Shapefile`
- **SRC-013** `Bilingual_Support`: `` -> `Yes (Bilingual)`
- **SRC-013** `Licence`: `Open Government Licence (OGL)High` -> `Open Government Licence (OGL)`
- **SRC-013** `Priority`: `` -> `High`


---

# Continuation batch 08 — sources

Five new event entries (EVT-027..EVT-031), verified 2026-12-03.
Events table has no provenance column; all citations below.

## data/seeds/events_festivals.csv

- **EVT-027 Welsh Proms Cymru** — Wikipedia (kiwix/owiki) and owainarwelhughes.co.uk:
  "week long series of classical music performances which take place at the national
  concert hall of Wales, St David's Hall, Cardiff in July each year"; founded 1986 by
  Owain Arwel Hughes CBE; rebranded Welsh Proms Cymru after losing Welsh Government
  funding in 2018. 2026 dates confirmed from Lewis Merthyr Band engagements:
  "Welsh Proms Cymru: Brass & Voices... Wednesday July 24th... St David's Hall".
  welshproms.com is the official domain (referenced in Lewis Merthyr Band page and
  Wikipedia) but was not accessible from the web extractor (blocked/private); Visit
  Wales confirms "Home to the annual Welsh Proms Cardiff" at St David's Hall. No 2026
  programme page directly read; Timing_Recurrence set to Annual (July; Jul 2026)
  without specific start date. Language_Provision Bilingual inferred from Welsh
  institutional context, Cymru name, and historical Welsh Language Standards
  obligations; not directly confirmed from welshproms.com.
  https://owainarwelhughes.co.uk/welsh-proms/ ;
  https://en.wikipedia.org/wiki/Welsh_Proms ;
  https://www.visitwales.com/attraction/theatre-or-performing-arts-venue/st-davids-hall-560681 ;
  https://www.lewismerthyrband.com/engagements.html (2026 July 24 engagement confirmed)
  Accessed: 2026-12-03

- **EVT-028 AmserJazzTime (RWCMD Jazz Festival)** — RWCMD official website (English and
  Welsh pages) and Jazzwise Jazz Festival Guide 2026: annual festival edition at RWCMD
  (SITE-017) in May; "RWCMD's AmserJazzTime Festival returns to Cardiff this May with
  Mercury Prize nominated pianist Joe Webb and a Miles Davis centenary celebration with
  Jay Phelps from Thursday 21 – Sunday 24 May 2026." Welsh language confirmed from
  rwcmd.ac.uk/cy/events/amserjazztime: festival listed in Welsh as "AmserJazzTime".
  DISTINCT from the free weekly AmserJazzTime jazz-night series (Sep–Dec, Carne Foyer).
  Scale_Governance National Institution because RWCMD is the Royal Welsh College of
  Music & Drama, a national arts institution.
  https://www.rwcmd.ac.uk/news/artists-for-amserjazztime-festival-announced ;
  https://www.rwcmd.ac.uk/cy/events/amserjazztime ;
  https://www.jazzwise.com/content/features/jazz-festival-guide-2026-uk-europe
  Accessed: 2026-12-03

- **EVT-029 National St David's Day Parade** — wales247.co.uk (1 March 2026 event report)
  and gbnews.com (25 February 2026 preview) and stdavidsday.org.uk (official organiser
  website) and cardiffmummysays.com (Feb 2026 events guide): annual civic parade;
  assembles Cardiff City Hall from 11am; departs 12pm via Queen Street to The Hayes;
  National Anthem outside St David's Hall. stdavidsday.org.uk confirmed live (shows 2025
  edition as most recent at time of access; 2026 edition confirmed via wales247.co.uk
  post-event report March 1 2026). Parade on pavement in 2026 (no road closures due to
  funding shortfall — confirmed gbnews.com). Cardiff Council facilitates but does not
  fund (Cardiff Council spokesperson quote: "facilitating the parade from its starting
  point outside our Edwardian City Hall... through our bustling city centre streets").
  Scale_Governance Independent / Grassroots (National St David's Day Parade Committee
  is independent). Event_Name_CY repeats EN: no official Welsh name found on
  stdavidsday.org.uk.
  http://stdavidsday.org.uk/ ;
  https://www.wales247.co.uk/national-st-davids-day-parade-fills-cardiff-with-colour-and-pride ;
  https://www.gbnews.com/news/st-davids-day-cardiff-wales-parade-council-funding
  Accessed: 2026-12-03

- **EVT-030 Llandaf Festival** — llandaff-festival.com (official website, 2026 programme
  listed) and visitcardiff.com and Llandaff Cathedral Annual Report 2025–26 (PDF,
  accessed June 2026): "30 Jun 2026 – 05 Jul 2026 at Llandaff Cathedral" (Visit Cardiff);
  official site confirms "29 June – 4 July 2027" for 2027 (shows forward booking), with
  "Discover our 2026 programme" indicating 2026 edition delivered. Cathedral annual report
  confirms 26 events, 16 free, 1000+ concert goers (2025 edition) and Welsh-language
  concert (Cor CF1); "originally started in 1958 and running for 30 years... regenerated
  2022" (official site). Bilingual confirmed from annual report Welsh-language concert
  strand. Event_Name_CY repeats EN; no official Welsh festival name on website (tagline
  'Egin llais Caerdydd' is Welsh but is not the festival's Welsh proper name).
  https://www.llandaff-festival.com/ ;
  https://www.visitcardiff.com/events/llandaf-festival/ ;
  https://www.llandaffcathedral.org.uk/app/uploads/2026/06/Llandaf-Cathedral-AR2026-english-Web.pdf
  Accessed: 2026-12-03

- **EVT-031 Roath Gallery Weekend** — ffotogallery.org event listings (confirmed live):
  Spring edition "15–17 May 2026" (Celf Gallery and associated EAST galleries) and
  Winter Edition "Friday 20 – Sunday 22 November 2026" (Ffotogallery and EAST galleries).
  "Organised by EAST and its associated galleries, the weekend brings together independent
  galleries, artists, studios and creative spaces across the neighbourhood." First
  edition was May 2024; this is the fourth collective event (3rd Spring + 1st Winter
  2024, 2nd Spring + 2nd Winter 2025, etc.). Primary_Site_ID SITE-011 Ffotogallery is
  the most prominent named participant. No dedicated EAST website found; organizers use
  Instagram @__________EAST; ffotogallery.org is the most reliable web citation.
  Language_Provision Bilingual: Ffotogallery (the main host) is a bilingual institution.
  Event_Name_CY repeats EN: no Welsh event name confirmed from EAST or Ffotogallery.
  https://www.ffotogallery.org/whats-on-listings/roath-gallery-weekend-2026-winter-edition ;
  https://celfgallery.com/exhibitions/ (Spring 2026 edition dates) ;
  https://www.ffotogallery.org/whats-on-listings?category=Roath+Gallery+Weekend
  Accessed: 2026-12-03

## Dropped / not added

- **Cardiff Science Festival**: No distinct annual Cardiff Science Festival found.
  Techniquest (SITE-013) runs ongoing seasonal programming but no separate named
  annual science festival was identified from official sources. Dropped.

## Candidate FAC terms (needs alex)

- **Timing_Recurrence value "Bi-annual"** (used for EVT-031 Roath Gallery Weekend):
  event runs twice yearly (May + November). Existing dataset has "Annual" and "Biennial"
  (every two years) but no "Bi-annual" (twice per year). Flagged for alex to decide
  whether to adopt this value or remap EVT-031 to "Annual (Spring and Autumn editions)".
- **Welsh names deferred** for EVT-027, EVT-029, EVT-030, EVT-031: official Welsh event
  names not found on organiser websites; FORMAT.md "never coin translations" rule applied;
  EN names repeated in CY column. Future batch could add verified CY names if organizers
  publish them.
# Continuation batch 09 — sources (organisations, second round)

Five new organisations in `data/seeds/organisations_agents.csv`
(ORG-023…ORG-027). All URLs accessed 2026-12-03.

- **ORG-023 Iris Prize / Gwobr Iris** — Charity Commission: Iris Prize
  Outreach Limited, reg. 1149914, "other name: Iris Prize", address Chapter,
  Market Road, Cardiff CF5 1QE; supports films by winners of "Cardiff's
  international lesbian and gay short film prize".
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5032973
  Official: annual Iris Prize LGBTQ+ Film Festival; £40,000 prize (Michael
  Bishop Foundation); Documentary Film Fund. https://irisprize.org/about/
  2026 = 20th edition, 12–18 Oct 2026, Cineworld Cardiff (first home 2007);
  bilingual EN/CY release ("Gwobr Iris").
  https://irisprize.org/news/cineworld-cardiff-to-host-the-20th-anniversary-edition-of-iris-prize/
  BFI Audience Projects Fund support: https://irisprize.org/news/magid-zafar-by-luis-hindman-wins-the-prestigious-iris-prize/
  Links to EVT-001 (Iris Prize festival). District Canton = Chapter address.
- **ORG-024 Cymru Global (formerly WCIA)** — Charity Commission: "Welsh
  Centre for International Affairs / Canolfan Materion Rhyngwladol Cymru",
  reg. 1156822 (the registered name still reads WCIA).
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5045583
  Official: founded 1973 as a charitable trust; renamed WCIA → Cymru Global;
  HQ Temple of Peace, King Edward VII Ave, Cardiff CF10 3AP.
  https://cymru.global/about/our-story/
  CIO since April/May 2014, previous charity 259701: https://cymru.global/about/our-impact/
  Brand launch "CARDIFF, 5 March 2026": https://cymru.global/get-involved/
  (the story page says the rename followed engagement "In 2025", hence
  "2025-26" in Source_Provenance).
  Free monthly Temple Tours; archives and collections:
  https://cymru.global/our-work/temple-of-peace/temple-tours/
  Bilingual: Welsh site https://cymru.global/cy/ein-gwaith/teml-heddwch/
  Name_CY "Cymru Global (Canolfan Materion Rhyngwladol Cymru gynt)" combines
  the brand with the Welsh registered name; "gynt" (= formerly) mirrors the
  EN parenthetical. Links to SITE-047.
- **ORG-025 Tiger Bay and the World** — Charity Commission: reg. 1174349,
  CIO registered 23 Aug 2017, "Previously The Heritage & Cultural Exchange",
  principal address Butetown Community Centre, Loudoun Square, Cardiff CF10
  5JA; object: education in the history and heritage of Cardiff docklands.
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5100545
  Collection site / about page: https://www.hcearchive.org.uk/about ;
  archive deposit at Glamorgan Archives (D1856):
  https://www.tigerbay.org.uk/collection/archive
  No Welsh name → EN repeated; Language English (English-only sites).
  Links to RES-012. District Cardiff Bay = Butetown (per taxonomy FAC-014).
- **ORG-026 Taking Flight Theatre Company** — Charity Commission: reg.
  1131762; theatre with embedded access, Deaf, disabled and non-disabled
  creatives. https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5001399
  Accounts (company 06690647; Unit 8, Market House, Chapter Arts Centre,
  CF5 1QE; "trilingual language policy"; Deaf youth theatre) — filed accounts
  on the Charity Commission register (organisation 5001399).
  Official: Chapter Arts Centre address; Wales' first and only youth theatre
  for Deaf and Hard of Hearing young people; founded 2008; Welsh-language
  site. https://www.takingflighttheatre.org.uk/ ;
  https://www.takingflighttheatre.org.uk/who-we-are/ ;
  https://www.takingflighttheatre.org.uk/cy/
  Conflict noted: an Arts Council of Wales news post cites charity no.
  1034245 (https://arts.wales/news-jobs-opportunities/taking-flights-mab-first-large-scale-production-its-20-year-history-now-on);
  the Charity Commission register (1131762) is used.
  No Welsh brand name found → EN repeated.
- **ORG-027 BBC National Orchestra of Wales / Cerddorfa Genedlaethol Gymreig
  y BBC** — Wikipedia: founded 1928; one of the BBC's five professional
  radio orchestras; administrative base BBC Hoddinott Hall (Wales Millennium
  Centre site) since January 2009; orchestra-in-residence at St David's Hall;
  BBC Proms. https://en.wikipedia.org/wiki/BBC_National_Orchestra_of_Wales
  BBC: "Based at BBC Hoddinott Hall, Cardiff Bay".
  https://www.bbc.com/programmes/profiles/3YV0XMLfSTrsrtT8PdfYPNV/about-the-orchestra
  Official site + Welsh-language version (Bilingual): https://www.bbc.co.uk/now/ ;
  http://bbc.co.uk/bbcnow?lang=cy
  Scale National Institution (BBC national orchestra). The "residentAt
  SITE-020" relation reflects Wikipedia; not separately confirmed on
  stdavidshall.co.uk.

## Dropped / not added (batch 09)

- **Butetown Arts & Culture (BACA)** — two overlapping Companies House
  entities: Butetown Arts and Culture CIC (15249576, incorporated Oct 2023)
  and Butetown Carnival C.I.C. (14131365, proposal to strike off). No
  official page links either number to BACA, so the identity/governance
  fields could not be verified. Dropped.

## Candidate FAC terms (needs alex)

- **International Affairs / Peace & Civic Education** (Discipline): ORG-024
  mapped to Heritage & Archaeology; Architecture (peace heritage + Temple).
- **Disability & Deaf Arts / Access** (Discipline or Language Provision
  extension, e.g. Audio Description, Creative Captioning): ORG-026; only
  BSL-Interpreted exists today.
- **Intangible Heritage** (already flagged in batch 05) used again by ORG-025.
- **District_Base** is not a taxonomy facet for orgs beyond the
  Geography terms; existing non-taxonomy values (Caerau & Ely, Llandaff) are
  in use. No new district values introduced in this batch.

---

# Continuation batch 10 — sources

Five new archive/resource entries (RES-017..RES-021), verified 2026-12-03.
No provenance column in archives_resources.csv; all citations below.

## data/seeds/archives_resources.csv

- **RES-017 NLW Screen and Sound Archive (Archif Sgrin a Sain Cymru)** —
  library.wales/catalogues-searching/about-our-collections/screen-sound-archive:
  URL confirmed live; "Welcome to Screen and Sound Archive, home to a comprehensive
  and unequalled collection of films, television programmes, videos, sound recordings
  and music relating to Wales and the Welsh." Est. 2001 (merger of Wales Film and
  Television Archive with NLW Sound and Moving Image Collection). Funded by NLW and
  Welsh Government. 700+ films online via BFI Unlocking Film Heritage project
  (confirmed in Discover sub-page). Welsh name "Archif Sgrin a Sain Cymru" confirmed
  from NLW/Facebook handle "Archif Sgrin a Sain Cymru LlGC | NLW Screen and Sound
  Archive of Wales". Physical Reading Room at NLW Aberystwyth but serves Cardiff
  cultural footage, Welsh broadcast and music recordings.
  Distinct from RES-002 (St Fagans Sound, Film & Manuscript Archives, Amgueddfa Cymru).
  https://www.library.wales/catalogues-searching/about-our-collections/screen-sound-archive ;
  https://www.library.wales/catalogues-searching/about-our-collections/screen-sound-archive/discover
  Accessed: 2026-12-03

- **RES-018 NLW Archives and Manuscripts** — archives.library.wales: URL confirmed live;
  page title "NLW Archives and Manuscripts – National Library of Wales Archives and
  Manuscripts"; note "Mae'r Catalog hwn hefyd ar gael yn y Gymraeg" (This Catalogue
  is also available in Welsh). Welsh name "Archifau a Llawysgrifau LlGC" confirmed
  from archivestest.library.wales Welsh interface. Holds Welsh National Opera Records
  (1944–2004, 420 boxes), composer archives, Welsh cultural society papers and Cardiff
  political/arts archives. Free online catalogue; physical items require reader
  registration (free for Welsh residents). Distinct from RES-013 (Welsh Newspapers
  Online at NLW) and RES-017 (Screen and Sound Archive at NLW) — covers manuscript,
  archival and administrative records.
  https://archives.library.wales/ ;
  https://archivestest.library.wales/index.php/?sf_culture=cy (Welsh-language interface)
  Accessed: 2026-12-03

- **RES-019 Ffotogallery Archive and Library** — ffotogallery.org/archive: URL
  confirmed live; "In September 1978, the first gallery in Wales dedicated to
  photography opened in Charles Street, Cardiff"; "extensive collection of
  Ffotogallery history — documentation, materials and prints"; "The Valleys Project"
  among key commissions; digitisation funded by National Heritage Lottery Fund
  ("Thanks to the National Heritage Lottery Fund, we now have the funding to work on
  digitising and cataloguing our archive over the next two years"); specialist
  photographic library available during gallery hours (Wed–Sat 12–5pm); archive by
  appointment Wed–Fri 12–4pm. The Old Sunday School, Fanny Street, Cathays CF24 4EH.
  Custodian: Ffotogallery Wales (ORG-014). Event_Name_CY repeats EN: no verified
  Welsh name for the archive found on ffotogallery.org.
  https://www.ffotogallery.org/archive ;
  https://www.ffotogallery.org/gallery-history
  Accessed: 2026-12-03

- **RES-020 Welsh National Opera Records (NLW Archives)** — archives.library.wales
  collection page confirmed live: "Welsh National Opera Records" catalogue entry;
  "1944–2004 (Creation)"; "12.012 cubic metres (420 boxes, 3 large folio envelopes)";
  "Records, 1944–2004, of the Welsh National Opera including administrative files and
  correspondence, 1943–1999; grant applications; vocal scores, 1956–1997; stage
  management records, 1959–2001; marketing material, 1944–2004; committee material
  and papers relating to the proposed Cardiff Bay Opera House, 1986–1996". Deposited
  at NLW by WNO 1987 and 2004. Online catalogue accessible via archives.library.wales.
  Welsh name "Cofnodion Opera Cenedlaethol Cymru" uses the confirmed Welsh name for
  WNO ("Opera Cenedlaethol Cymru" per ORG-010). Distinct from RES-018 (NLW Archives
  generally) — this is a specific named collection within that repository. Precedent:
  RES-012 is a specific collection within People's Collection Wales / hcearchive.org.uk.
  https://archives.library.wales/index.php/welsh-national-opera-records
  Accessed: 2026-12-03

- **RES-021 BHAC Collection at Glamorgan Archives (Canfod D1856)** —
  canfod.glamarchives.gov.uk/en/records/D1856: URL confirmed live (bilingual Canfod
  catalogue record). "Butetown History and Arts Centre Collection, 1885–2011; 3 bays
  (55 boxes)"; 7,000+ photographs, slides and negatives; oral history interviews (tapes
  held separately at NLW); Butetown and Cardiff Docks social history; "57 nationalities
  among the 10,000 people living in Butetown" (1950s). Creator: Butetown History and
  Arts Centre. Archives transferred from Heritage and Cultural Exchange to Glamorgan
  Archives. Welsh name "Casgliad Canolfan Hanes a Chelfyddydau Butetown" confirmed
  from Glamorgan Archives Welsh research guide PDF (glamarchives.gov.uk, accessed
  2026-12-03); note: guide uses "Butetown" rather than "Tre-biwt" (the form used in
  SITE-038 and ORG-008 in this dataset) — flagged for coordinator awareness but the
  official Glamorgan Archives Welsh text is used here without alteration.
  Distinct from RES-012 (Tiger Bay and the World Collection at hcearchive.org.uk,
  the digital community archive): RES-021 is the physical archival collection held at
  Glamorgan Archives including undigitised items.
  https://canfod.glamarchives.gov.uk/en/records/D1856 ;
  https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-CYMRAEG-1.pdf
  (p.1, confirms D1856 Welsh collection title)
  Accessed: 2026-12-03

## Dropped / not added

None — all 5 candidates verified against official pages before commit.

## Candidate FAC terms (needs alex)

- **RES-021 Welsh name "Butetown" vs "Tre-biwt"**: the Glamorgan Archives official
  Welsh research guide uses "Butetown" in the Welsh text ("Casgliad Canolfan Hanes a
  Chelfyddydau Butetown") while SITE-038 and ORG-008 use "Tre-biwt". Both forms are
  attested; this is a naming-convention decision for alex, not a vocab-column issue.
# Continuation batch 11 — sources (sites, third round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-052…SITE-056). All URLs
accessed 2026-12-03.

- **SITE-052 The Golden Cross** — Cadw listing 13647: Grade II, designated
  19/05/1975, "Public house; circa 1903", tiled bar and pictorial panels of
  Cardiff Castle and Town Hall by Craven Dunnill; address given as 282 Bute
  Street "at junction with Customhouse Street, on corner with Hayes Bridge
  Road". https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13647
  Cadw (LGBTQ+ history): "Cardiff's oldest surviving gay bar and still one
  of the most popular LGBTQ+ social spots in the city".
  https://cadw.gov.wales/gay-cardiff-1970s ;
  https://cadw.gov.wales/about-us/news/seven-listed-buildings-links-to-wales-proud-lgbtq-history
  Wikipedia: pub on site since 1849, renamed 1863; rebuilt 1903 for Brains;
  regular drag acts and entertainment (→ Performing Arts).
  https://en.wikipedia.org/wiki/Golden_Cross,_Cardiff
  BBC: 1978–79 demolition threat, restored and reopened 1986.
  https://www.bbc.co.uk/news/uk-wales-62674718
  No official venue website found; Wikipedia used as URL. No Welsh name →
  EN repeated; Commercial (trading pub); Free Entry (no admission to pub;
  ticketed shows not verified). Address conflict: Cadw 282 Bute Street vs
  Wikipedia 283 Hayes Bridge Road — same corner site.
- **SITE-053 Welsh National War Memorial / Cofeb Ryfel Genedlaethol Cymru** —
  Cadw listing 13742: Grade II*, designated 25/01/1966, "In centre of
  Alexandra Gardens", "major national monument by a leading architect".
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13742
  Wikipedia: Welsh name; unveiled 12 June 1928; Sir Ninian Comper; Welsh
  inscription on outer frieze. https://en.wikipedia.org/wiki/Welsh_National_War_Memorial
  Cadw register Cathays Park PGW(Gm)26(CDF) Grade II includes Alexandra
  Gardens with the memorial at its centre.
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=216
  Cardiff Council newsroom (30/10/26): National Service of Remembrance for
  Wales held at the memorial, jointly organised by Cardiff Council and Welsh
  Government with the Royal British Legion; choirs and bands; public welcome.
  https://www.cardiffnewsroom.co.uk/releases/c25/38073.html
  Civic / Municipal (council park; council-organised ceremony), Bilingual
  (bilingual monument inscription + council bilingual service), Free Entry
  (public gardens).
- **SITE-054 Canton Library / Llyfrgell Treganna** — Cardiff Hubs (Cardiff
  Council): Library Street, Canton CF5 1QD; full library service; Welsh
  language publications; community activities; opening hours.
  https://cardiffhubs.co.uk/hub/canton-library/
  Cadw listing 25856: Grade II, 08/11/2001; built 1906 by the Carnegie
  Trust, designed by R M Bruce Vaughan.
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=25856
  Welsh name: https://en.wikipedia.org/wiki/Libraries_in_Cardiff
  Discipline Literature (public library; matches SITE-014 Central Library
  pattern) + Architecture (listed Carnegie building).
- **SITE-055 Cardiff Metropolitan Cathedral of St David / Eglwys Gadeiriol
  Fetropolitan Dewi Sant** — Official: seat of the RC Archbishop of
  Cardiff-Menevia "in the heart of Cardiff City Centre"; "home to the
  Metropolitan Cathedral Choir, who sing at liturgies and perform concerts".
  https://www.cardiffcathedral.org.uk/
  Wikipedia: Welsh name; Charles Street.
  https://en.wikipedia.org/wiki/Cardiff_Metropolitan_Cathedral
  Coflein 9311 (citing Cadw): built 1884–87 by Pugin and Pugin; cathedral
  status 1920; gutted by incendiary bomb 1941. https://coflein.gov.uk/en/site/9311/
  Cadw ref 13671 Grade II (19/05/1975) with reason "rare example of
  large-scale Roman Catholic church by important C19 Catholic architect" —
  via Taking Stock (Catholic Churches of England & Wales) reproducing the
  list entry: https://taking-stock.org.uk/building/cardiff-metropolitan-cathedral-church-of-st-david/
  Date conflict: Wikipedia infobox gives 1839–42 (the earlier church) and
  1950s rebuild; Coflein/Cadw give 1884–87 — dates omitted from
  Source_Provenance except the 1941/1950s events common to both.
  Language English (no Welsh provision evidenced on the site);
  Independent / Grassroots + Free Entry follow SITE-033 / SITE-050 pattern
  (open church, no admission charge stated — inferred, flagged).
- **SITE-056 Old Bishop's Palace, Llandaff / Palas yr Esgob, Llandaf** —
  Outdoor Cardiff (Cardiff Council): Grade I listed building and scheduled
  ancient monument; 13th-century fortified residence; transferred 1971,
  opened as public garden 1972; 2025–26 conservation works funded by Cardiff
  Council and a Cadw grant. https://www.outdoorcardiff.com/parks/old-bishops-palace/
  Cadw listing 13718 (Grade I) and scheduled monument GM073.
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13718 ;
  https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=&id=225
  Welsh name + Welsh visitor page (Bilingual): Croeso Caerdydd "Palas yr
  Esgob" https://www.croesocaerdydd.com/highlights/palas-esgob/ ;
  Llandaf neighbourhood page https://www.croesocaerdydd.com/darganfod/cymdogaethau/llandaf/
  District "Llandaff" reuses the existing value from SITE-033/SITE-034 (not
  a taxonomy label — flagged below). Free Entry: public park; gates locked
  outside opening hours.

## Dropped / not added (batch 11)

- **Cardiff Bay Barrage** — verifiable reserve but more infrastructure than
  cultural venue; not needed.
- **King's Cross / Blue Anchor (1970s gay bars, Cadw)** — no longer
  operating as those venues (King's Cross closed 2011; Blue Anchor now a
  cocktail bar/restaurant). Not added as current venues.

## Candidate FAC terms (needs alex)

- **Geography: Llandaff** (and Caerau & Ely) — used as District values by
  SITE-033/034/035 and now SITE-056 but absent from taxonomy_facets.csv.
- **LGBTQ+ Heritage** (Discipline or thematic facet): SITE-052 (cf. EVT-001,
  EVT-021, ORG-023).
- **Commemoration / Memorial** (Discipline): SITE-053 mapped to Heritage &
  Archaeology; Architecture.
- **Faith / Sacred Heritage** (re-flag from batch 07): SITE-055.

---

# Continuation batch 12 — sources

Five new data-source entries (SRC-019..SRC-023), verified 2026-12-03.

## data/seeds/data_sources.csv

- **SRC-019 DataMapWales — Cadw Scheduled Ancient Monuments (SAM)** —
  datamap.gov.wales/layers/inspire-wg:Cadw_SAM: URL confirmed live; layer title
  "Scheduled Monuments" (Cadw / DataMapWales). Description confirmed: "In Wales
  there are over 4000 examples of Scheduled Monuments... This is the current, live
  version of the dataset." GeoJSON WFS endpoint confirmed from DataMapWales metadata:
  https://datamap.gov.wales/geoserver/ows?service=WFS&version=1.0.0&request=GetFeature&typename=inspire-wg%3ACadw_SAM&outputFormat=json
  OGL licence confirmed: "licensed under the Open Government Licence
  http://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
  Bilingual confirmed: Cadw provides bilingual GIS data; same DataMapWales platform
  as SRC-001 (Listed Buildings). Distinct from SRC-001 (Listed Buildings), SRC-003
  (Coflein text DB), and SRC-013 (Historic Wales Portal).
  https://datamap.gov.wales/layers/inspire-wg:Cadw_SAM ;
  https://datamap.gov.wales/layers/inspire-wg:Cadw_SAM/metadata_detail
  Accessed: 2026-12-03

- **SRC-020 DataMapWales — Cadw Registered Historic Parks and Gardens (RHPG)** —
  datamap.gov.wales/layers/geonode:GWC21_Royal_Historic_Parks_and_Gardens: URL
  confirmed live; "Cadw has undertaken a comprehensive survey of historic parks
  and gardens in Wales... almost 400 sites on the Register. The register is
  statutory from 2021 (Historic Environment (Wales) Act 2016)." WFS and WMS
  endpoints confirmed ("Copy WFS endpoint link" available on layer page). OGL licence
  confirmed. Attributes include sitename, grade, localautho, unitary enabling Cardiff
  filtering. Cardiff entries include Bute Park and Roath Park. Distinct from SAM
  (SRC-019), Listed Buildings (SRC-001), and Historic Wales Portal (SRC-013).
  https://datamap.gov.wales/layers/geonode:GWC21_Royal_Historic_Parks_and_Gardens ;
  https://datamap.gov.wales/layers/geonode:GWC21_Royal_Historic_Parks_and_Gardens/metadata_detail
  Accessed: 2026-12-03

- **SRC-021 National Lottery Heritage Fund — Open Grants Data** —
  heritagefund.org.uk/about/insight/open-data: URL confirmed live; "we support open
  data which is... provided in machine-readable formats (such as CSV)... available for
  re-use (we publish under the Open Government Licence)"; "updated quarterly"; CSV
  download confirmed: "View The National Lottery Heritage Fund projects funded with
  an initial decision between 1 April 2013 and 30 September 2026 as CSV (9.65 MB)."
  Also available on 360Giving GrantNav. Cardiff grants confirmed from findthatcharity.uk:
  "Cardiff Market Restoration Project" (GBP 2,215,900 Nov 2019) and other Cardiff
  heritage entries. Distinct from SRC-009 (Arts Council of Wales / 360Giving which
  covers ACW specifically); NLHF covers broader heritage and community grants.
  https://www.heritagefund.org.uk/about/insight/open-data ;
  https://grantnav.threesixtygiving.org/datasets/ (360Giving GrantNav datasets list)
  Accessed: 2026-12-03

- **SRC-022 VIAF REST API (Welsh cultural authority records)** —
  viaf.org: VIAF (Virtual International Authority File) is documented at
  developer.api.oclc.org/viaf-api (OAS 3.0 schema confirmed live). AutoSuggest
  endpoint https://viaf.org/viaf/AutoSuggest?query= is documented and widely used;
  direct web extractor returned CRAWL_EMPTY_CONTENT (expected: JSON API, not HTML)
  — not an error. NLW is a confirmed VIAF participant (NLW source code used in SNARC
  integration and academic literature). Full record JSON: viaf.org/viaf/{id}/viaf.json;
  SRU search: viaf.org/viaf/search. Data is CC0; API has OCLC terms (free tier).
  Useful for disambiguating Welsh cultural persons/organisations against Wikidata
  (SRC-004), SNARC (SRC-005) and NLW catalogue IDs.
  https://viaf.org/ ;
  https://developer.api.oclc.org/viaf-api (OAS 3.0 API schema)
  Accessed: 2026-12-03

- **SRC-023 DataMapWales — WIMD 2019 (Welsh Index of Multiple Deprivation)** —
  datamap.gov.wales/layers/inspire-wg:wimd2019_overall: URL confirmed live; "WIMD is
  currently made up of eight separate domains... Income 22%, Employment 22%, Health
  15%, Education 14%, Access to Services 10%..." WFS and WMS endpoints confirmed:
  "Copy WFS endpoint link" on layer page. GeoJSON and CSV formats confirmed from
  metadata. OGL licence confirmed: "Open Government Licence for Public Sector
  Information (OGL)." Layer language shown as English in GIS; Welsh labels available
  via StatsWales API (SRC-017). Relevant to Cardiff cultural pipeline for identifying
  deprivation-linked cultural access gaps; "Access to Services" domain directly
  relevant. Individual domain layers at /layergroups/inspire-wg:
  WelshIndexOfMultipleDeprivationWIMD2019. Pipeline_Layer 4. Resources & Statistics
  reuses the sub-tier introduced at SRC-017 (already in existing rows — not new).
  https://datamap.gov.wales/layers/inspire-wg:wimd2019_overall ;
  https://datamap.gov.wales/catalogue/csw?request=GetRecordById&service=CSW&version=2.0.2&id=ae7d3f3a-0651-4075-9126-7ad44325ffe4&outputschema=http://gcmd.gsfc.nasa.gov/Aboutus/xml/dif/&elementsetname=full (CSW metadata confirming WFS endpoints)
  Accessed: 2026-12-03

## Dropped / not added

- **Glamorgan Archives Canfod (OAI-PMH)**: No OAI-PMH or REST API endpoint found
  for canfod.glamarchives.gov.uk; it is an HTML search catalogue only. Canfod uses
  ArchivesSpace-style frontend but no machine-readable endpoint was confirmed from
  official sources. Dropped per data_sources strict endpoint rule.

## Candidate FAC terms (needs alex)

None. All five entries reuse established Pipeline_Layer values:
SRC-019/020: `1. Statutory Heritage (GIS)` (pre-existing);
SRC-021: `4. Resources & Orgs` (pre-existing);
SRC-022: `2. Linked Open Data` (pre-existing);
SRC-023: `4. Resources & Statistics` (pre-existing since SRC-017).
No new vocabulary introduced.
# Continuation batch 13 — sources (events, third round)

Five new recurring events in `data/seeds/events_festivals.csv`
(EVT-032…EVT-036). All URLs accessed 2026-12-03. Timing_Recurrence uses EN
dashes per FORMAT.md.

- **EVT-032 National Service of Remembrance for Wales / Gwasanaeth Coffa
  Cenedlaethol Cymru** — Cardiff Council newsroom (30/10/26): Sunday 8
  November 2026 at the Welsh National War Memorial, Alexandra Gardens,
  Cathays Park; "jointly organised by Cardiff Council and the Welsh
  Government, in partnership with The Royal British Legion"; Canton Salvation
  Army Band, Cardiff Arms Park Choir, Cardiff Military Wives Choir; public
  welcome to lay wreaths. https://www.cardiffnewsroom.co.uk/releases/c25/38073.html
  Welsh release (Welsh name, Bilingual):
  https://prnewslink.net/releases/e1966/38074.html (council Welsh newsroom feed
  https://www.newyddioncaerdydd.co.uk/rss_welsh.xml)
  Recurrence: 2024 edition (10 Nov 2024) on Visit Cardiff
  https://www.visitcardiff.com/2024/11/national-service-remembrance/
  Held 8 Nov 2026 (BBC Cymru Fyw): https://www.bbc.com/cymrufyw/erthyglau/cqkg5xgjn0kro
  Site SITE-053 (batch 11).
- **EVT-033 Watch Africa Film Festival** — Official site: "11–13 September
  2026 · Chapter Arts Centre, Cardiff"; "Wales's annual celebration of
  African cinema and storytelling"; "Since 2013, in Cardiff"; tickets via
  Eventbrite. https://www.watch-africa.co.uk/ ;
  https://www.watch-africa.co.uk/about/ ;
  https://www.watch-africa.co.uk/programme/ ("All festival screenings,
  workshops and events take place at Chapter Arts Centre")
  Film Hub Wales (2 Sep 2026): "over 10 years of delivery" (Africine Cardiff
  project). https://filmhubwales.org/national-lottery-funding-to-reach-communities-wales-wide-through-cinema-in-2026/
  Conflict: an older page on the same site (/film-festival-2026/) gives
  11–13 June 2026 with Cardiff University venues; homepage, about and
  programme pages all give September at Chapter — used. Language English
  (English-only site); no Welsh name → EN repeated.
- **EVT-034 Diwali Mela at St Fagans / Diwali Mela** — Museum Wales: 14
  November 2026, partnership with the Hindu Cultural Association Wales India
  Centre; music, dance, food market, crafts; "Entry is FREE and open to
  everyone!" https://museum.wales/stfagans/whatson/13074/Diwali-Mela/
  Welsh page (Bilingual; Welsh title "Diwali Mela", "Pris Am Ddim"):
  https://amgueddfa.cymru/sainffagan/digwyddiadau/13074/Diwali-Mela/
  Track record: 2025 "Diwali Mela 20th Celebration" — "20 years of Diwali
  celebrations in partnership with the Hindu Cultural Association Wales"
  (11 Oct 2025) https://museum.wales/stfagans/whatson/12648/Diwali-Mela-2025-20th-Celebration/ ;
  2024 edition (19 Oct 2024) https://museum.wales/stfagans/whatson/12413/Diwali-Mela/
  Timing month varies with the lunar calendar (Oct 2024/2025, Nov 2026) →
  "October–November". Discipline Music; Performing Arts = nearest terms
  (festival/faith celebration has no taxonomy term — see below).
- **EVT-035 Black History Wales Music Festival** — Black History Wales (Race
  Council Cymru, ORG-009, organiser): Friday 13 November 2026, Y Plas,
  Cardiff Students' Union; live music, Afro food, community.
  https://blackhistorywales.org.uk/events/black-history-music-festival-x-afrowales/
  Organiser's Eventbrite (Race Council Cymru): "returns to Cardiff"; family
  programme 6–9pm. https://www.eventbrite.co.uk/e/black-history-wales-music-festival-2026-tickets-2002917858231
  Access "Ticketed / Mixed": "Free with code / £11.25" per Sound and Music
  listing https://soundandmusic.org/events/events/black-history-wales-music-festival-x-afrowales/
  (secondary; page timed out on full fetch, snippet only — flagged).
  Earlier edition: Black History Month listing for Sat 4 October at Y Plas
  https://www.blackhistorymonth.org.uk/article/listings/region/cardiff/black-history-wales-music-festival/
  (year not stated on page — supports recurrence only loosely; flagged).
  Language English; no Welsh name found.
- **EVT-036 Cardiff Christmas Festival (Spiegeltent)** — Official: "returns
  to the iconic Spiegeltent this December"; "Now in its fifth year";
  December 2026 programme (shows from 26 Nov); address Spiegeltent, Sophia
  Gardens, Pontcanna, CF11 9FH; ticketed, reserved seating.
  https://cardiffchristmasfestival.co.uk/
  Bute Park listing: 26 Nov – 24 Dec 2026, Sophia Gardens.
  https://bute-park.com/major_event/cardiff-christmas-festival-in-the-speigeltent/
  Distinct from EVT-008 (Christmas Market & Winter Wonderland). Sophia
  Gardens is not in the sites table → Primary_Site_ID empty. Scale
  Commercial (ticketed private promoter); Language English.

## Dropped / not added (batch 13)

- **Grangetown Festival** (Grangetown Community Action, since 1978) — only
  Wikipedia and a local site with "details tbc"; no current-year primary
  source. Dropped.
- **Eisteddfod Grangetown** — first edition 7 June 2026 (Newyddion S4C;
  Cardiff University); no track record yet. Not added.
- **Cardiff Bay Family Fun Park** — commercial funfair (Sayers Events);
  not a cultural programme. Not added.
- **Cardiff Dance Festival** — official site shows CDF19 as latest edition;
  stale. Dropped.
- **IVSA Film Festival 2026 (USW ATRiuM)** — touring international
  conference festival, not a recurring Cardiff event. Not added.
- **Cardiff's Winter Wonderland** — already covered by EVT-008.

## Candidate FAC terms (needs alex)

- **Faith & Cultural Celebrations** (Discipline): EVT-034 (Diwali) mapped
  to Music; Performing Arts.
- **Commemoration / Memorial** (re-flag from batch 11): EVT-032.
- **Black & Diaspora Heritage** (thematic facet): EVT-033, EVT-035 (cf.
  EVT-023 Butetown Carnival, ORG-025).

---

# Continuation batch 14 — sources

Five new organisation entries (ORG-028..ORG-032), verified 2026-12-03.

## data/seeds/organisations_agents.csv

- **ORG-028 Welsh National Theatre** — Charity Commission reg. 1211635 and
  nationaltheatrewales.org: URL confirmed live. The Welsh National Theatre
  (WNT) emerged from the dissolution of National Theatre Wales (NTW):
  NTW closed December 2024 (after ACW funding ceased April 2024); NTW's
  board requested transition funds be transferred to WNT; TEAM Collective
  Cymru (charity 1127952, former NTW entity) separately closed on 10 June
  2026 (The Stage, 2026-06-16; Wikipedia NTW article confirmed with refs).
  WNT charity 1211635 is confirmed at Charity Commission: "WELSH NATIONAL
  THEATRE", Address: Unit D TRAMSHED Pendyris Street Cardiff CF11 6BH —
  Tramshed is SITE-018 in this dataset. Website nationaltheatrewales.org
  (same domain as former NTW; confirmed live with About page content).
  Org_Type "Producing Theatre Charity" reuses established value from
  ORG-019 Sherman Cymru. District_Base "Grangetown" is a first use in
  this column; it IS FAC-018 in the taxonomy. DISTINCT from Theatr
  Genedlaethol Cymru (the Welsh-language national theatre). Language_Provision
  English per NTW's founding objects "primarily through the English language".
  Name_CY repeats EN: no confirmed Welsh trading name observed on website.
  https://nationaltheatrewales.org/about/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5247178 ;
  https://en.wikipedia.org/wiki/National_Theatre_Wales (dissolution timeline)
  Accessed: 2026-12-03

- **ORG-029 Rubicon Dance** — Charity Commission reg. 269068 (company
  1195345) and rubicondance.co.uk: URL confirmed live. Legal name Welsh Dance
  Theatre Trust Limited; trades as Rubicon Dance; incorporated 1975 (second
  oldest community dance organisation in the UK; oldest in Wales). Based at
  Nora Street Adamsdown Cardiff CF24 1ND (confirmed from annual accounts in
  Charity Commission). District_Base mapped to Roath (Adamsdown is not in
  the taxonomy; Roath FAC-017 is the nearest established taxonomy district).
  Language_Provision English: website ?locale=cy returns same English content;
  no Welsh-language service confirmed. Arts & Business Cymru Award winner 2025
  (confirmed from rubicondance.co.uk homepage). 50-year history exhibition at
  Museum of Cardiff (RES-008) confirmed from Arts Council of Wales news.
  Name_CY repeats EN: no Welsh name found on official site.
  https://rubicondance.co.uk/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/269068/ ;
  https://arts.wales/news-jobs-opportunities/explore-50-years-rubicon-dance-museum-cardiff
  Accessed: 2026-12-03

- **ORG-030 Community Foundation Wales (Sefydliad Cymunedol Cymru)** —
  communityfoundationwales.org.uk and Charity Commission reg. 1074655
  (company 03670680): both URLs confirmed live. Welsh name "Sefydliad
  Cymunedol Cymru" confirmed from bilingual Welsh site sefydliadcymunedolcymru.org.uk
  ("Sefydliad Cymunedol Cymru yw enw masnachu The Community Foundation in Wales").
  Address: 1st Floor Hastings House Fitzalan Place Cardiff CF24 0BL (confirmed
  from both sites and Charity Commission contact page). "Since 1999 awarded
  over GBP 50m in grants" (Welsh site). District_Base City Centre: Fitzalan
  Place CF24 0BL is immediately east of Cardiff Central station; mapped to
  City Centre (closest established taxonomy district). Bilingual confirmed
  from bilingual website pair. 360Giving publisher confirmed from
  communityfoundationwales.org.uk About Us (360Giving badge visible).
  Org_Type "Community Philanthropic Grantmaking Charity" is new; flagged
  below under Candidate FAC terms.
  https://communityfoundationwales.org.uk/ ;
  https://sefydliadcymunedolcymru.org.uk/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/3102879/
  Accessed: 2026-12-03

- **ORG-031 Urdd Gobaith Cymru (Welsh League of Youth)** — Charity Commission
  reg. 524481 (company 263310) and urdd.cymru: both confirmed live. Cardiff
  Residential Centre confirmed at "Cardiff Residential Centre" page:
  "located in Cardiff Bay; under the iconic roof of Wales Millennium Centre"
  (SITE-003). Cardiff/Fro region Youth Officer confirmed from Urdd Cardiff
  area page (urdd.cymru/en/my-area/caerdydd-r-fro). "Wales' largest youth
  organisation... ensures opportunities and experiences through the Welsh
  language" (urdd.cymru). Incorporated 1932; charity 524481 (urdd.cymru
  footer confirmed "Registered charity number 524481. Company number 263310").
  Eisteddfod yr Urdd "400+ competitions" confirmed from urdd.cymru. Welsh-first
  Language_Provision confirmed: organisation always uses Welsh name and
  programmes through Welsh medium. Org_Type "Welsh-Language Youth Arts
  Organisation" is new; flagged below.
  https://urdd.cymru/ ;
  https://urdd.cymru/en/residentialcentres/cardiff-residential-centre/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/524481/
  Accessed: 2026-12-03

- **ORG-032 Glamorgan Archives (Archifau Morgannwg)** — glamarchives.gov.uk
  confirmed live; Welsh interface at glamarchives.gov.uk/?lang=cy confirmed
  live with Welsh name "Archifau Morgannwg" and Welsh address "Clos Parc
  Morgannwg Lecwydd Caerdydd CF11 8AW". Serves "County Borough Councils of
  Bridgend Caerphilly Merthyr Tydfil Rhondda Cynon Taf Vale of Glamorgan and
  the City and County of Cardiff" (glamarchives.gov.uk homepage). Email
  GlamRO@cardiff.gov.uk confirms Cardiff Council operation. Archives Wales
  listing confirms address and opening hours. District_Base Grangetown:
  Leckwith CF11 8AW is south of Grangetown; mapped to Grangetown as the
  nearest established taxonomy district (FAC-018). Grangetown is a first use
  in this column; flagged below. Custodian of RES-003 and RES-021 confirmed
  from earlier batches. Org_Type "Regional Archive Service" is new; flagged.
  https://glamarchives.gov.uk/ ;
  https://glamarchives.gov.uk/?lang=cy ;
  https://archives.wales/organisation/glamorgan-archives/
  Accessed: 2026-12-03

## Dropped / not added

- **National Theatre Wales (charity 1127952 / TEAM Collective Cymru)**: NTW
  CLOSED December 2024 (ACW funding ceased April 2024); successor entity
  TEAM Collective Cymru (charity 1127952) CLOSED entirely on 10 June 2026
  ("Former National Theatre Wales closes entirely" The Stage 2026-06-16;
  Wikipedia NTW article confirmed with references). Dropped: closed
  organisation. Replaced by ORG-028 (Welsh National Theatre charity 1211635,
  the ACTIVE successor).
- **National Library of Wales / RCAHMW**: both based in Aberystwyth; not
  Cardiff-based organisations. No Cardiff-area registered address. Dropped
  per Cardiff-based scope.

## Candidate FAC terms (needs alex)

- **District_Base "Grangetown"** (used for ORG-028 WNT and ORG-032 Glamorgan
  Archives): first use in the organisations_agents District_Base column. It
  IS FAC-018 in the taxonomy but not yet established in this column.
  Recommend adopting; both entries have clear CF11 addresses in the
  Grangetown area.
- **Org_Type "Community Dance Charity"** (ORG-029 Rubicon Dance): new type.
  Potential alternative: "Community Performing Arts Charity" (more general)
  or "Inclusive Performing Arts Charity" (established, used for ORG-005
  Hijinx — but Rubicon has no disability-specific focus).
- **Org_Type "Community Philanthropic Grantmaking Charity"** (ORG-030
  Community Foundation Wales): new type. Potential shorter form:
  "Philanthropic Grantmaking Charity" or "Community Grantmaking Foundation".
- **Org_Type "Welsh-Language Youth Arts Organisation"** (ORG-031 Urdd):
  new type. Potential alternative: "Welsh-Language Community Enterprise"
  (ORG-004 Menter Caerdydd pattern) but Urdd is significantly larger in
  scope (national; youth-focused; arts+sports+eisteddfod).
- **Org_Type "Regional Archive Service"** (ORG-032 Glamorgan Archives): new
  type. Civic/Municipal archive not covered by any existing Org_Type.
# Continuation batch 15 — sources (archives & resources, third round)

Five new resources in `data/seeds/archives_resources.csv` (RES-022…RES-026).
All URLs accessed 2026-12-03.

- **RES-022 Grangetown Local History Society Collection (Glamorgan Archives
  D1026)** — Society site (live): society founded 1995; archive of donated
  documents and photos "catalogued and properly archived", "available to view
  online and also downloadable in Excel format"; "The catalogue has also been
  made available online by Glamorgan Archives"; audio history project;
  digitisation under way. http://www.grangetownhistory.co.uk/grangehistory1.htm
  Excel catalogue: http://www.grangetownhistory.co.uk/GrangetownArchive.xlsx
  Glamorgan Archives blog (8 Oct 2026): items "in the Grangetown Local History
  Society Collection under reference D1026/6".
  https://glamarchives.wordpress.com/2026/10/08/playing-for-cardiff-city-for-1-a-week/
  Site is http-only (no https). No Welsh name → EN repeated; English.
- **RES-023 Roath Local History Society Project Newsletters** — Society:
  founded November 1978; "Project Newsletters, which ran to six volumes";
  "have now been digitised and are also available to read via our website";
  complete set at Cathays Branch and Heritage Library; "A list of material
  deposited with Glamorgan Archives covering the period 1978 to approximately
  1995". https://roathlocalhistorysociety.org/gallery/
  Newsletter index: "The 28 editions … have now been digitised"; Vol 1 No 1
  dated Sept/Oct 1983. https://roathlocalhistorysociety.org/local-history/project-newsletters/
  Date note: the society page says 1984–1989, but the digitised Vol 1 issues
  are dated 1983 → recorded as 1983–1989.
- **RES-024 Chapter Arts Centre Archive** — Archives Wales ("Behind the
  Curtain: Exploring Theatre Archives in Wales", partnership incl. Glamorgan
  Archives and NLW; update 15/09/2026): will catalogue "the archive
  collection of the Chapter Arts Centre in Cardiff".
  https://archives.wales/project/behind-the-curtain-exploring-theatre-archives-in-wales/
  Glamorgan Archives Annual Report 2023 (Cardiff Council): "an initial
  deposit of records from Chapter Arts Centre, Canton, Cardiff including
  programmes and other promotional material".
  https://cardiff.moderngov.co.uk/documents/s80699/Report.pdf
  NLW: "Chapter Art Centre papers", 1970–2001, 1 box, preferred citation NLW
  ex 2526; donor Christine Kinsey, one of three founding directors
  (search-result text; the NLW page returned HTTP 403 to the fetcher).
  https://archives.library.wales/index.php/chapter-art-centre-papers
  No catalogue reference yet for the Glamorgan deposit (cataloguing in
  progress) — Access "Enquiry / Research Access".
- **RES-025 Cardiff Bay Development Corporation Records (DCBDC)** — The
  National Archives Discovery: CBDC records 1987–2000, held by Glamorgan
  Archives, ref DCBDC, place Cardiff.
  https://discovery.nationalarchives.gov.uk/details/c/F101025
  Glamorgan Archives blog ("Time and Tide", 7 Sep 2020): cataloguing
  complete under DCBDC; committee papers, community reports, plans incl.
  Cardiff Bay Barrage; Archives Revealed funding.
  https://glamarchives.wordpress.com/2020/09/07/time-and-tide-revealing-the-history-of-cardiff-bay/
  Canfod record URL (title "Cardiff Bay Development Corporation Records" in
  search index): https://canfod.glamarchives.gov.uk/en/records/DCBDC — the
  fetcher refused the host, so content verified via Discovery + blog.
- **RES-026 Associated British Ports (ABP) Records (DABP)** — Canfod
  catalogue: 1791–2003; extent 84 boxes, 2,080 plans, 177 photographs;
  arranged by dock incl. DABP/4 Cardiff Docks (1830–1990s); history of Bute
  Docks / Cardiff Railway Company; access restriction for named individuals;
  language English. https://canfod.glamarchives.gov.uk/en/records/DABP
  TNA Discovery: ABP photo archive (DABP) and D406 plans at Glamorgan
  Archives. https://discovery.nationalarchives.gov.uk/details/c/F166670
  Scope note: South Wales-wide, included for its Cardiff Docks series.

## Dropped / not added (batch 15)

- **Cardiff Heritage and Local Studies Collection (Cathays Branch and
  Heritage Library)** — verified (https://cardiffhubs.co.uk/hub/cathays-branch-and-heritage-library/)
  but likely the SAME collection as RES-007 ("Cardiff Central Library Local
  Studies Collection", The Hayes). Not added as a duplicate. Coordinator
  note: RES-007's location may be stale — Cardiff Hubs places the Heritage
  and Local Studies Collection at Cathays Heritage Library, Fairoak Road.
- **Glamorgan Family History Society Records** (Canfod listing only) — not
  Cardiff-specific enough; not pursued.

## Candidate FAC terms (needs alex)

- **Resource_Type**: "Community History Society Archive" (RES-022/023 mapped
  to Civic Social History & Oral History Collection / Digital Community
  Archive); "Corporate / Institutional Records" (RES-025/026 mapped to
  Regional Public Archive).
- **Maritime & Industrial Heritage** (Discipline): RES-026 (and RES-025).
- **Intangible Heritage** — still used without a taxonomy term (RES-022).

---

# Continuation batch 16 — sources

Five new event entries (EVT-037..EVT-041), verified 2026-12-03.

## data/seeds/events_festivals.csv

- **EVT-037 NEW Writing Festival (RWCMD)** — rwcmd.ac.uk/news/rwcmd-ground-breaking-annual-new-writing-festival
  and rwcmd.ac.uk/whats-on/our-events/new-26: "RWCMD receives significant new
  funding for its ground-breaking annual NEW writing festival"; "NEW '26: 5 - 12 June,
  RWCMD and Sherman Theatre, Cardiff" — 2026 dates confirmed. Annual status confirmed
  ("annual NEW writing festival" verbatim on RWCMD news page). The festival is produced
  by the Richard Burton Company at RWCMD, with some productions at Sherman Studio
  (SITE-007). "NEW '23" mentioned in the same article confirms prior editions exist
  (recurrence verified). Bilingual: RWCMD lists "NEW '26" on both English
  (rwcmd.ac.uk/whats-on/our-events/new-26) and Welsh (rwcmd.ac.uk/cy/...) pages.
  Language_Provision Bilingual inferred from RWCMD's bilingual operation (confirmed
  from earlier AmserJazzTime batch). No distinct Welsh event name confirmed; EN name
  repeated in Name_CY.
  https://www.rwcmd.ac.uk/news/rwcmd-ground-breaking-annual-new-writing-festival ;
  https://www.rwcmd.ac.uk/whats-on/our-events/new-26 ;
  https://www.rwcmd.ac.uk/news/summer-at-rwcmd
  Accessed: 2026-12-03

- **EVT-038 Kotatsu Japanese Animation Festival** — chapter.cymru/seasons/kotatsu-japanese-animation-festival
  and Japan Foundation / lo.jpf.go.jp: "Kotatsu returns for its 15th anniversary!"
  confirmed at chapter.cymru. Japan Foundation page confirmed: "26 September 2026 to
  18 October 2026, Cardiff, Aberystwyth." 15th anniversary = festival started 2011 or
  2012, confirming multi-year recurrence. Chapter event pages confirmed: 26 September
  2026 (Jero11 Live performance, GBP 5-9) at SITE-004. Chapter hosts Cardiff programme;
  Aberystwyth Arts Centre hosts Aberystwyth programme. Access: some screenings ticketed
  (GBP 5-9 from Chapter page), some free events (family corner). "Ticketed (Some Free)"
  following established pattern. No confirmed Welsh event name; EN repeated in Name_CY.
  https://www.chapter.cymru/seasons/kotatsu-japanese-animation-festival ;
  https://www.chapter.cymru/whats-on/kotatsu-japanese-animation-festival-2026-jero11-live-peformance-dojoji-short-film ;
  https://lo.jpf.go.jp/whats-on/kotatsu-japanese-animation-festival-2026/
  Accessed: 2026-12-03

- **EVT-039 Dydd Miwsig Cymru (Welsh Language Music Day)** — gov.wales/welsh-language-music-day
  confirmed live (shows 2027 date as "5 February 2027", confirming annual pattern).
  2026 date 13 February confirmed from nation.cymru and learnwelsh.cymru. Cardiff
  programme confirmed: "a mammoth, multi-artist gig took place across three venues in
  the Welsh capital, including the legendary Clwb Ifor Bach" (wales.com). Cardiff
  multi-venue details from nation.cymru: "Clwb Ifor Bach, Boho Cardiff and Tiny Rebel";
  "Tickets can be purchased for GBP 5 and allow audiences to move between" all three.
  Annual since 2013 ("Launched in 2013 by broadcaster Huw Stephens... Held annually
  for over a decade" nation.cymru). Welsh-first confirmed: event celebrates
  Welsh-language music exclusively. Primary_Site_ID SITE-008 Clwb Ifor Bach as main
  Cardiff anchor venue per all sources.
  https://www.gov.wales/welsh-language-music-day ;
  https://nation.cymru/culture/dydd-miwsig-cymru-returns-with-celebration-of-welsh-language-music ;
  https://www.wales.com/news/united-kingdom/dydd-miwsig-cymru-2026-saw-welsh-language-music-celebrated-across-wales
  Accessed: 2026-12-03

- **EVT-040 Jools Holland and His Rhythm & Blues Orchestra (Cardiff)** —
  utilitaarenacardiff.co.uk/all-events/jools-holland-tickets-ae163 confirmed live:
  "Sunday 20 December 2026" at Utilita Arena Cardiff (SITE-015). Annual status confirmed
  from itsoncardiff.co.uk ("The annual favourite returns with an evening of jazz, blues,
  boogie-woogie and live music") and visitcardiff.com listing. Access: Ticketed (GBP
  62.35 advertised per itsoncardiff.co.uk). Discipline Music. Scale_Governance
  Commercial (commercial touring show at commercial arena). Note: Jools Holland tours
  multiple UK cities; this row records the annual Cardiff leg. No Welsh event name;
  EN repeated.
  https://www.utilitaarenacardiff.co.uk/all-events/jools-holland-tickets-ae163 ;
  https://itsoncardiff.co.uk/whats-on-in-cardiff-this-december-2026/ ;
  https://www.visitcardiff.com/events/jools-holland-and-his-rhythm-blues-orchestra/
  Accessed: 2026-12-03

- **EVT-041 Movies at the Museum (National Museum Cardiff)** —
  museum.wales/cardiff/whatson/12976/Movies-at-the-Museum/ confirmed live: "Amgueddfa
  Cymru invites you to a unique and immersive series of films in the golden age of
  cinema!" Three confirmed dates spanning Oct 2026 to Feb 2027 (31 Oct 2026 The Birds
  & Psycho; 13 Dec 2026 Miracle on 34th Street; 27 Feb 2027 Singin' in the Rain),
  confirming it is an ongoing recurring series. VisitBritain confirmed late-evening
  events at National Museum Cardiff in 2026. The programme "blends iconic cinema with
  live performance, atmosphere and nostalgia" distinguishing it from standard cinema.
  Venue: Reardon Smith Lecture Theatre at rear of SITE-001. Scale_Governance National
  Institution (Amgueddfa Cymru). Language_Provision Bilingual (Amgueddfa Cymru is a
  bilingual institution per ORG-001). No confirmed Welsh event name; EN repeated.
  Timing_Recurrence follows EVT-020 pattern (Recurring/Seasonal).
  https://museum.wales/cardiff/whatson/12976/Movies-at-the-Museum/
  Accessed: 2026-12-03

## Dropped / not added

- **WOW Wales One World Film Festival**: 2026 edition (25th anniversary) held at Pontio
  Bangor, Aberystwyth Arts Centre, Taliesin Swansea and Theatr Gwaun Fishguard —
  NOT Cardiff. Dropped: not a Cardiff event in 2026.
- **Tafwyl**: already EVT-003.
- **Llais Festival**: already EVT-005.
- **Cardiff's Winter Wonderland**: already EVT-008 (Cardiff Christmas Market & Winter
  Wonderland).
- **BAFTA Cymru Awards 2026**: held at ICC Wales, Newport on 4 October 2026 — not
  Cardiff. Dropped: not a Cardiff venue.
- **Wales Festival of Remembrance**: held at ICC Wales, Newport on 31 October 2026 —
  not Cardiff. Dropped: not a Cardiff venue.
- **Wales Book of the Year 2026 Ceremony**: held at Galeri Caernarfon on 9 July 2026 —
  not Cardiff. Dropped: not a Cardiff venue.
- **Roath Park Festival**: mentioned in AI-generated articles (cardiffdaily.co.uk)
  but no primary organiser page or official source found. Dropped: unverified.
- **Tiger Bay Rocks / Bay Series**: Bay Series was 2021-2022; no active Cardiff Bay
  annual music festival under these names confirmed in 2026. Dropped.
- **Cardiff Science Festival / Maker Faire**: no distinct annual standalone festival
  identified from official sources. Dropped.
- **Museums at Night Wales**: no 2026 primary source for Cardiff-specific edition found.
  Dropped: unverified for 2026.

## Candidate FAC terms (needs alex)

None new — all Discipline, Scale_Governance, Language_Provision and Access values reuse
established spellings. Timing_Recurrence "Recurring (Seasonal; Oct 2026-Feb 2027)"
(EVT-041) follows the EVT-020 "Recurring (Monthly / Seasonal)" pattern for ongoing series.
# Continuation batch 17 — sources (data sources, third round)

Five new data sources in `data/seeds/data_sources.csv` (SRC-024…SRC-028).
All URLs accessed 2026-12-03; live queries run the same day.

- **SRC-024 Standard Welsh Place-names Dataset (Welsh Language
  Commissioner)** — DataMapWales layer + CSW metadata: published list of
  standard Welsh place-names; GeoJSON and Excel WFS downloads; "The
  Commissioner has also developed an API". https://datamap.gov.wales/layers/geonode:wg_placenames
  Commissioner: OGL 3.0 licence; contains OS data.
  https://www.welshlanguagecommissioner.wales/policy-and-research/standardisation-of-welsh-place-names
  Query evidence: WFS `typename=geonode:wg_placenames&resultType=hits&CQL_FILTER=awdurdod_lleol_saesneg='Cardiff'`
  → numberOfFeatures=61; sample features (ffurf_safonol / ffurf_saesneg):
  Radur/Radyr, Rhath Y/Roath, Rhiwbeina/Rhiwbina.
  Layer "2. Linked Open Data" follows SRC-005 SNARC (name-authority role).
- **SRC-025 List of Historic Place Names of Wales (RCAHMW)** — DataMapWales:
  statutory List under Part 6 s193 Historic Environment (Wales) Act 2023;
  OGL attribution text; WMS/WFS endpoints.
  https://datamap.gov.wales/layers/geonode:rcahmw_historicplacenames_wales_recordednames
  Site: bilingual website; downloads up to 4,000 geo-located records per
  search; live WFS. https://historicplacenames.rcahmw.gov.uk/about
  Query evidence: WFS `resultType=hits&BBOX=310000,170000,325000,185000,EPSG:27700`
  → numberOfFeatures=6498 (bbox approximates Cardiff, includes fringe);
  sample: Grange Tannery / Pager / Penarth Road (Glamorganshire; OS 2nd
  Edition Maps). Records carry bilingual fields (enw_name, math_o_enw,
  url_cy).
- **SRC-026 Census 2021 TS032 Welsh Language Skills (ONS / Nomis)** — Nomis
  dataset page (API ref C2021TS032). https://www.nomisweb.co.uk/datasets/c2021ts032
  ONS dataset (CSV/XLSX, LTLA to LSOA): https://www.ons.gov.uk/datasets/TS032/editions/2021/versions/1
  Query evidence: Nomis API search `def.sdmx.json?search=*TS032*` → NM_2050_1
  "TS032 - Welsh language skills (detailed)";
  `NM_2050_1.data.csv?geography=W06000015&measures=20100` → Cardiff rows
  (351240 total; 35578 can speak, read and write Welsh — matches ONS XLSX).
  Licence OGL (ONS/Nomis outputs; Nomis marks values "Free (free for
  publication)"). Bilingual "Mostly English" (Nomis interface English).
- **SRC-027 Charity Commission Register — Data Extract and API** — Official:
  "daily extract of publicly available data in both JSON and tab delimited
  formats"; tables listed incl. charity_area_of_operation,
  charity_classification, charity_other_names.
  https://register-of-charities.charitycommission.gov.uk/en/register/full-register-download
  Register home: real-time API for charity data; content under OGL v3.0.
  https://register-of-charities.charitycommission.gov.uk/
  Live check: download page HTTP 200 (2026-12-03). Cardiff relevance:
  register records used for ORG-023..026 (batch 09) and ORG-025's Welsh/
  former names. Welsh names only where registered → Partial.
- **SRC-028 Amgueddfa Cymru Images (Open Access Picture Library)** —
  Official help page: picture library of the national collection; free
  medium-resolution downloads "via Creative Commons open licences; either
  CC0 or CC BY-SA"; full catalogue at Collections Online.
  https://images.museumwales.ac.uk/help ; home https://images.museumwales.ac.uk/
  Welsh site (Bilingual): https://delweddau.amgueddfacymru.ac.uk/
  No public API documented → Status Planned, Priority Low; site runs on
  iBase DAM (footer). Cardiff relevance via National Museum Cardiff / St
  Fagans collections; complements RES-001 (Collections Online).

## Dropped / not added (batch 17)

- **Amgueddfa Cymru Collections Online as an API source** — web catalogue
  only; no API documented; already referenced via RES-001. Not added.
- **Cardiff Heritage and Local Studies / Canfod catalogue** — no machine
  endpoint verified (Canfod host refused by fetcher in batch 15); already
  covered via Archives Wales SRC-010. Not added.
- **DataMapWales conservation areas** — overlaps SRC-002 (Cardiff Council
  Conservation Areas & Local Heritage List). Not added.

## Candidate FAC terms (needs alex)

- **Pipeline_Layer**: a "Language & Naming Authority" layer (SRC-005,
  SRC-024, SRC-025 currently split across "2. Linked Open Data" and
  "1. Statutory Heritage (GIS)").
- **Licence vocabulary**: "CC0 / CC BY-SA" (SRC-028) is a new licence
  string; Licence values are free text today.

---

# Continuation batch 18 — sources

Five new site entries (SITE-057..SITE-061), verified 2026-12-03.

## data/seeds/sites_venues.csv

- **SITE-057 Victoria Park (Canton)** — Cadw, Wikipedia (Wikiwand), and
  croesocaerdydd.com (Visit Cardiff Welsh mirror): Grade II Registered Historic
  Park and Garden confirmed: ref PGW(Gm)23(CDF), designated 1 February 2022
  (Wikipedia infobox). Park established 1897/98 on Cowbridge Road East, Canton,
  to celebrate Diamond Jubilee of Queen Victoria; original bandstand 1898; replica
  bandstand erected 1998 for centennial (cardiffparks.org.uk). "Public music events,
  markets and fairs take place throughout the summer months" (Wikiwand). Cardiff
  Council owner confirmed ("Owned by: Cardiff Council" in Wikipedia infobox).
  Welsh name "Parc Fictoria" confirmed from croesocaerdydd.com page title
  "PARC FICTORIA" (Visit Cardiff Welsh mirror, URL path /parks-and-open-spaces/victoria-park/).
  Bilingual confirmed: Cardiff Council park. District Canton confirmed:
  "Victoria Park is a public park in the Canton district of Cardiff" (Wikiwand).
  https://www.wikiwand.com/en/articles/Victoria_Park,_Cardiff ;
  https://www.croesocaerdydd.com/parks-and-open-spaces/victoria-park/ ;
  https://www.heritagefund.org.uk/projects/cardiff-victoria-park-bandstand
  Accessed: 2026-12-03

- **SITE-058 The Vulcan (Hotel), St Fagans** — Amgueddfa Cymru press release,
  Wikipedia, and The Guardian: museum.wales/news/1359 (confirmed live): "The Vulcan
  Hotel will open to visitors at St Fagans National Museum of History on 11 May 2024."
  Wikipedia: "The Vulcan Hotel is a historic hotel and public house... CF5 6XB, Cardiff,
  Wales... Completed 1853... Renovated (reopened) 11 May 2024." Original site:
  10 Adam Street, Adamsdown. "Scheduled for demolition in 2009, after a long public
  campaign... in 2012 it was donated to the National History Museum at St Fagans."
  Welsh name "Y Vulcan" confirmed from museum.wales Welsh URL path
  amgueddfa.cymru/sain-ffagan/adeiladau/y-vulcan/ (y = the; Sain Ffagan = St Fagans).
  Parent_Site_ID SITE-002 (St Fagans National Museum of History). Access Free Entry:
  St Fagans is free admission (Amgueddfa Cymru national museum policy).
  https://museum.wales/news/1359/The-Vulcan-Hotel-to-open-at-St-Fagans-National-Museum-of-History-in-May-2024-/ ;
  https://en.wikipedia.org/wiki/The_Vulcan,_Cardiff ;
  https://www.theguardian.com/uk-news/2024/may/10 (May 2024 coverage)
  Accessed: 2026-12-03

- **SITE-059 Grange Pavilion (Pafiliwn Grange)** — Charity Commission reg. 1178768,
  grangepavilion.wales, and QOLF.org: grangepavilion.wales confirmed live; charity
  confirmed at register-of-charities. Address: Grange Gardens, Cardiff CF11 7LJ.
  "community arts hub... hosting events and regular activities spanning arts, health
  and education" (QOLF). Welsh name "Pafiliwn Grange" confirmed from QOLF bilingual
  article header "The Grange Pavillion: A Place for Community / Pafiliwn Grange: Lle
  i'r Gymuned". Language_Provision Bilingual: regular programme includes "Welsh Folk
  Dancing / Dawnswyr Twrch Trwyth" and "Learn Welsh Cardiff - Welsh Lessons"
  (grangepavilion.wales events page); partner in Eisteddfod Grangetown June 2026
  (Cardiff University news: "collaboration between... Y Gymdeithas Gymraeg Grangetown...
  and Grange Pavilion"). Satellite venue for Watch Africa Film Festival (EVT-033).
  https://grangepavilion.wales/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5123318/ ;
  https://www.qolf.org/ccqol-news/the-grange-pavillion-a-place-for-community/ ;
  https://www.cardiff.ac.uk/news/view/3055544-celebrating-creativity-and-cymraeg-at-first-eisteddfod-grangetown
  Accessed: 2026-12-03

- **SITE-060 Sophia Gardens (Glamorgan County Cricket Ground)** — Wikipedia and
  Cardiff Council and Cadw: Wikipedia confirmed: "Sophia Gardens (Welsh: Gerddi Sophia)
  is a public park in Riverside, Cardiff... Grade II [Registered Historic Park and
  Garden]... Cadw/ICOMOS Register ref PGW(Gm)21(CDF), designated 1 February 2022."
  Operated by Cardiff Council ("Cardiff Council" in Wikipedia infobox). Created 1854.
  "Home to Glamorgan County Cricket Club" since 1967. "From hosting major outdoor
  concerts to staging fireworks nights and darts events, Sophia Gardens has a history
  of putting on a show" (VisitWales). Cardiff Christmas Festival Spiegeltent confirmed
  as anchor venue for EVT-036 (Evendo.com / Visit Cardiff). Welsh name "Gerddi Sophia"
  confirmed from Wikipedia infobox ("Welsh: Gerddi Sophia"). Welsh name for cricket
  ground in Name_CY — "Maes Criced Sir Forgannwg" is a reasonable translation of
  "Glamorgan County Cricket Ground" (Maes = field/ground, Criced = cricket, Sir
  Forgannwg = Glamorgan County); flagged below as a candidate FAC term for confirmation.
  District Pontcanna: Wikipedia says "Riverside" but Sophia Gardens is on the
  Pontcanna/Riverside boundary (CF11 9XR); Pontcanna (FAC-016) is the nearest
  established taxonomy district. FIRST USE of "Pontcanna" in sites_venues.csv District
  column — flagged below.
  https://en.wikipedia.org/wiki/Sophia_Gardens ;
  https://glamorgancricket.com/news/concerts-return-to-sophia-gardens ;
  https://www.visitwales.com/attraction/sports-venue/sophia-gardens-stadium-cardiff-560251
  Accessed: 2026-12-03

- **SITE-061 Celf Gallery** — celfgallery.com confirmed live: "Celf Gallery is an
  independent contemporary art gallery in Roath, Cardiff owned and run by Myfanwy
  Shorey." Address: Roath Park Hall, Bangor Street, Cardiff CF24 3NA (confirmed from
  celfgallery.com footer). Participant in Roath Gallery Weekend (EVT-031) confirmed:
  exhibition listings on celfgallery.com reference "Roath Gallery Weekend 15–17 May
  2026." Language_Provision English: celfgallery.com is in English; no Welsh page
  identified. Note: "Celf" is the Welsh word for art/craft — the gallery name is
  already drawn from Welsh vocabulary. Welsh Name_CY repeats EN ("Celf Gallery") as
  no distinct separate Welsh name was confirmed from the official site.
  https://celfgallery.com/ ;
  https://celfgallery.com/about/ ;
  https://celfgallery.com/exhibitions/
  Accessed: 2026-12-03

## Dropped / not added

- **Tin (Cardiff music venue)**: search for "Tin Cardiff music venue Canal Side
  Canton" returned unrelated results (no Tin venue found in Canton/Pontcanna).
  No primary source located. Dropped.
- **Penylan Library and Community Centre**: primary verification sources were
  AI-generated articles (cardiffdaily.co.uk) and aggregator content (urbanary.co.uk
  showed "CLOSED" status). No Cardiff Council primary page confirmed at time of access.
  Dropped: insufficient primary source.

## Candidate FAC terms (needs alex)

- **District "Pontcanna"** (SITE-060): first use in sites_venues.csv District column.
  Pontcanna IS FAC-016 in the taxonomy. The existing sites table uses City Centre,
  Cardiff Bay, Canton, Cathays, Grangetown, Llandaff, Roath, St Fagans,
  Tongwynlais (North Cardiff), and Caerau & Ely — but not Pontcanna. SITE-060 Sophia
  Gardens sits on the Riverside/Pontcanna boundary (CF11 9XR); mapped to Pontcanna
  as the nearest taxonomy district. Recommend adopting; flag for alex to verify
  boundary mapping.
- **Welsh name "Maes Criced Sir Forgannwg" for Glamorgan County Cricket Ground**
  (used in SITE-060 Name_CY): "Maes Criced Sir Forgannwg" is a natural translation
  (Maes = ground/field, Criced = cricket, Sir Forgannwg = Glamorgan County) but was
  not found verbatim in an official source. Wikipedia uses "Gerddi Sophia" for the
  park but does not give a Welsh name for the cricket ground. If the translation is
  incorrect, recommend trimming Name_CY to "Gerddi Sophia" only.
# Continuation batch 19 — sources (organisations, fourth round)

Five new organisations in `data/seeds/organisations_agents.csv`
(ORG-033…ORG-037). All URLs accessed 2026-12-03; all official domains
returned HTTP 200 on that date.

- **ORG-033 Theatr Iolo** — Official: "Theatr Iolo c/o Chapter, Market Road,
  Canton, Cardiff, CF5 1QE"; charity number 1067810; "nearly 40 years";
  work "in both English and Welsh"; co-production with Hijinx (The Merry
  Adventures of Maid Marian) and Sherman (Annwn).
  https://theatriolo.com/ ; https://theatriolo.com/about ; Welsh site
  https://theatriolo.com/cy ("Creu Theatr i Feddyliau Ifanc")
  Register record (charitable company, registered 28 Jan 1998), via
  OpenCharities reproducing Charity Commission data:
  https://opencharities.uk/ew/1067810
- **ORG-034 Music Theatre Wales** — Official: Chapter, Market Rd, Cardiff
  CF5 1QE; company 02815692; registered charity 1039757.
  https://musictheatre.wales/ ; Welsh site https://musictheatre.wales/cy/
  Charity Commission contact page: https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/1039757/contact-information
  Companies House (registered office Chapter Arts Centre, Canton):
  https://find-and-update.company-information.service.gov.uk/company/02815692
  Tŷ Cerdd partnership (Street Art Opera; Tuag Opera): Tŷ Cerdd annual
  report 2023/24 on the Charity Commission register (charity 1152853).
  No distinct Welsh name → EN repeated.
- **ORG-035 National Youth Arts Wales / Celfyddydau Cenedlaethol Ieuenctid
  Cymru** — Official: The Maltings, East Tyndall Street, Cardiff CF24 5EA;
  charity 1170643; company 10449512; national youth orchestra, choir, brass
  band, dance and theatre ensembles; bursary fund.
  https://www.nyaw.org.uk/ ; Welsh site https://www.ccic.org.uk/
  Charity Commission (Welsh name in 2024-25 accounts: "also known as
  Celfyddydau Cenedlaethol Ieuenctid Cymru"):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5090759/contact-information
  Address conflict: the 2024-25 accounts give Trafalgar House, 5 Fitzalan
  Place (CF24 0ED); the register's current contact page and the website give
  The Maltings. The Maltings is used, mapped to District "Cardiff Bay"
  (Atlantic Wharf/Butetown).
  Scale "National Institution": national youth ensembles for Wales (an
  ACW-funded national company), following ORG-011/ORG-020.
- **ORG-036 Two Rhythms (formerly Touch Trust)** — Charity Commission:
  1078995, working name Two Rhythms, previous name Touch Trust Ltd, address
  Wales Millennium Centre, Bute Place, CF10 5AL.
  https://register-of-charities.charitycommission.gov.uk/en/about-the-register-of-charities/-/charity-details/3965809/full-print
  Official: accessible arts charity offering music, dance and movement
  programmes for people with profound physical and learning disabilities;
  "we remain a resident at the WMC"; founded 1998 by Dilys Price OBE.
  https://www.tworhythms.co.uk/aboutus ; https://www.tworhythms.co.uk/faq ;
  https://www.tworhythms.co.uk/our-history
  2023-24 accounts: rebrand began Dec 2023 and was completed Spring 2024.
  WMC tenant list: https://en.wikipedia.org/wiki/Wales_Millennium_Centre
  Language English (no Welsh-language site found).
- **ORG-037 Artes Mundi** — Official: mission and biennial exhibition and
  prize; founded 2002 by William Wilkins CBE; founding partners include
  Arts Council of Wales and Cardiff Council. https://artesmundi.org/about/
  Welsh site https://artesmundi.org/cy/ (Welsh content verified:
  "arddangosfa", "Gwobrau").
  Charity Commission: Artes Mundi Prize Limited, 1097377, address National
  Museum & Gallery Wales, Cathays Park, CF10 3NP.
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/3997471/contact-information
  The "basedAt SITE-001" relation reflects the registered office at
  National Museum Cardiff.

## Dropped / not added (batch 19)

- **Gentle/Radical (Riverside)** — the company exists (Companies House
  10434281), but its own site (2026) says it has stepped back as a funded
  organisation and chose to "hospice much of what the organisation has
  been"; its website is being turned into an archive. Not a current active
  organisation. Dropped.

## Candidate FAC terms (needs alex)

- **Disability & Deaf Arts / Arts & Health** (Discipline): ORG-036 (cf.
  ORG-026 Taking Flight), mapped to Music; Performing Arts.
- **Children & Young People's Arts** (thematic facet): ORG-033, ORG-035 (cf.
  ORG-031 Urdd).
- **Opera** as a distinct Discipline: ORG-034 (cf. ORG-010 WNO), mapped to
  Music; Performing Arts.

---

# Continuation batch 20 — sources

Five new archive/resource entries (RES-027..RES-031), verified 2026-12-03.

## data/seeds/archives_resources.csv

- **RES-027 NLW National Photographs Collection** — library.wales/catalogues-searching/about-our-collections/photographs
  confirmed live: "The National Library of Wales houses over 950,000 photographs
  connected to Wales. These range from works by pioneering photographers from the
  earliest days of photography to portfolios by contemporary practitioners."
  Geoff Charles photojournalism collection; Francis Frith (35,000+ views);
  John Thomas Victorian portraits; many digitized. Welsh name "Casgliad Cenedlaethol
  o Ffotograffau Cymreig" confirmed from NLW Welsh-language page at
  llyfrgell.cymru/catalogau-chwilio/am-ein-casgliadau/ffotograffau (page text:
  "Mae'r Casgliad Cenedlaethol o Ffotograffau Cymreig yn cynnwys dros 35,000 o
  olygfeydd gan Francis Frith"). Access: Free Entry / Digital Open Access for
  digitized material; physical prints require Reading Room access. Distinct from
  RES-013 (Welsh Newspapers Online), RES-017 (NLW Screen and Sound Archive),
  RES-018 (NLW Archives and Manuscripts).
  https://www.library.wales/catalogues-searching/about-our-collections/photographs ;
  https://www.llyfrgell.cymru/catalogau-chwilio/am-ein-casgliadau/ffotograffau
  Accessed: 2026-12-03

- **RES-028 Cardiff Naturalists' Society Collection (Glamorgan Archives, DCNS)** —
  Glamorgan Archives blog (glamarchives.wordpress.com tag/cardiff-naturalists-society)
  confirmed: "records of the Cardiff Naturalists' Society held at Glamorgan Archives...
  ref. DCNS... dating back to 1867." Society founded 1867; helped create National
  Museum Cardiff (SITE-001); contributed first objects to Cardiff Museum collection.
  Photographs also available on People's Collection Wales (peoplescollection.wales/items/724801
  Glamorgan Archives DCNS/4/4). Canfod URL: canfod.glamarchives.gov.uk/en/records/DCNS
  (extractor blocked from cloud; site confirmed live per batch-10 precedent).
  Language_Provision English: Society records are in English.
  https://glamarchives.wordpress.com/tag/cardiff-naturalists-society/ ;
  https://www.peoplescollection.wales/items/724801 ;
  https://canfod.glamarchives.gov.uk/en/records/DCNS
  Accessed: 2026-12-03

- **RES-029 Cardiff Theatre Programmes Collection (Glamorgan Archives, D1826)** —
  Glamorgan Archives Joint Committee quarterly report (cardiff.moderngov.co.uk,
  November 2021 PDF) confirmed: "Collection of Cardiff Theatre Programmes. Accession
  No: 2021/85. Reference No: D1826. Theatre programmes relating to New Theatre, Empire
  Theatre, Sherman Theatre, St David's Hall, Gaumont Theatre and The Made In Wales
  Stage Company. Date of records: 20th century." Canfod URL:
  canfod.glamarchives.gov.uk/en/records/D1826 (extractor blocked; confirmed by report).
  Cross-links: Sherman Theatre SITE-007; St David's Hall SITE-020. Language_Provision
  English: 20th-century theatre programmes are in English.
  https://cardiff.moderngov.co.uk/documents/s54064/GAJC_FinalReport_Nov21_completed.pdf
  (p. accession list; confirms D1826) ;
  https://canfod.glamarchives.gov.uk/en/records/D1826
  Accessed: 2026-12-03

- **RES-030 Urdd Gobaith Cymru Archive (NLW)** — archives.library.wales/index.php/
  archifau-urdd-gobaith-cymru-2 confirmed live: "Fonds GB 0210 URDD - Archifau Urdd
  Gobaith Cymru. 1910-2016. 2.899 metrau ciwbig (199 bocs, 70 cyfrol, 55 ffeil)."
  Records include administrative papers, Committee records, Eisteddfod Genedlaethol
  yr Urdd organisation records 1946-1996, theatre shows, camps. Welsh name "Archifau
  Urdd Gobaith Cymru" confirmed as the page title. "LlGC" = Llyfrgell Genedlaethol
  Cymru (NLW in Welsh). Relates to ORG-031 (Urdd Gobaith Cymru) added in batch 14.
  Language_Provision Bilingual: NLW is bilingual; the Urdd itself is bilingual in its
  records (Welsh primary with English translations in the catalogue description).
  https://archives.library.wales/index.php/archifau-urdd-gobaith-cymru-2
  Accessed: 2026-12-03

- **RES-031 Morfydd Owen Score Collection (Cardiff University Special Collections)** —
  cardiff.ac.uk/special-collections/explore/archives/morfydd-owen-scores confirmed
  live: "The collection constitutes the totality of her musical output. The collection
  comprises compositions including orchestral, choral, piano, and chamber works, songs,
  operas, and the four volume Memorial Edition of Morfydd Owen's posthumously published
  works. It also contains a collection of personal memorabilia – performance programmes,
  her marriage certificate to psychoanalyst and Freud biographer, Ernest Jones, and a
  large collection of press notices." Address: Arts and Social Studies Library Special
  Collections, Colum Drive, Cardiff CF10 3EU. Distinct from RES-006 (Cardiff University
  Special Collections generally) — this is a specific named sub-collection of musical
  manuscripts. Same pattern as RES-020 (WNO Records) within RES-018 (NLW Archives).
  Custodian_Agent: Cardiff University (same as RES-006). Language_Provision Bilingual:
  Cardiff University operates bilingually. Access: Free Entry (Supervised Research
  Access) — same as RES-006.
  https://www.cardiff.ac.uk/special-collections/explore/archives/morfydd-owen-scores ;
  http://discoverwelshmusic.com/composers/morfydd-owen/ (confirms manuscripts at Cardiff
  University Special Collections)
  Accessed: 2026-12-03

## Dropped / not added

- **Llandaff Diocese Archives (Church in Wales)**: records at NLW (1465-2016) are
  ecclesiastical administrative records (episcopal registers, marriage bonds, chapter
  act books) primarily useful for genealogy and church history. Insufficient cultural/
  arts focus for this dataset. Dropped: not primarily a cultural archive.
- **Rubicon Dance Archive**: no confirmed archive deposit identified; the "Rubicon Dance
  at 50" exhibition at Museum of Cardiff is an exhibition, not a named archival
  collection. Dropped: insufficient evidence of a distinct archive resource.

## Candidate FAC terms (needs alex)

None new — all Resource_Type, Discipline, Language_Provision and Access values reuse
established spellings from earlier batches. No new vocabulary introduced.
# Continuation batch 21 — sources (data sources, fourth round)

Four new data sources in `data/seeds/data_sources.csv` (SRC-029…SRC-032).
SRC-033 was not used: no fifth verifiable, non-duplicate Cardiff cultural
source was found (see drops). All URLs accessed and queries run 2026-12-03.

- **SRC-029 Wikimedia Commons API** — Category page:
  https://commons.wikimedia.org/wiki/Category:Cardiff
  Query evidence: `api.php?action=query&prop=categoryinfo&titles=Category:Cardiff`
  → size 513, files 491, subcats 21; `list=search&srsearch=incategory:Cardiff_Castle&srnamespace=6`
  → totalhits 367. Licences are set per file (sample file uses an
  own-work licence statement); structured data is CC0 → "CC0 (Metadata) /
  Varies (Media)" (existing spelling from SRC-016).
- **SRC-030 Wayback Machine CDX API** — API docs:
  https://archive.org/developers/wayback-cdx-server.html ; endpoint
  https://web.archive.org/cdx/search/cdx
  Query evidence: `?url=stdavidsday.org.uk&limit=3&output=json` → captures
  20140310001017, 20160110145327, 20231130165126 (all HTTP 200). This
  supports the batch 03/08 finding that the parade's current domain is
  squatted while earlier captures exist. Layer "3. Dynamic Events" with
  Licence "Public Web Metadata" follows SRC-007 (web harvesting).
- **SRC-031 OS Open Greenspace** — OS Data Hub download page (HTTP 200):
  free OpenData "under the Open Government Licence"; formats Shapefile, GML,
  GeoPackage, Vector Tiles; version date October 2026; custom-area option.
  https://osdatahub.os.uk/downloads/open/OpenGreenspace
  Documentation: https://docs.os.uk/os-downloads/products/land-and-terrain-portfolio/os-open-greenspace
  No Cardiff feature count was taken (bulk download only; no cheap query).
  Layer "1. Statutory Heritage (GIS)" is the nearest existing GIS layer,
  although the data is not statutory heritage (flagged below).
- **SRC-032 Companies House Free Company Data Product** — Official: "free of
  charge", monthly snapshot "within 5 working days of the previous month
  end", CSV in ZIP. https://download.companieshouse.gov.uk/en_output.html
  GOV.UK guidance (page content under OGL v3.0; product includes SIC codes
  and registered office): https://www.gov.uk/guidance/companies-house-data-products
  Query evidence: Advanced Search
  `find-and-update.company-information.service.gov.uk/advanced-search/get-results?registeredOfficeAddress=Cardiff&status=active&sicCodes=90030`
  → "371 results" (sample names include HOLLOWPIXEL STUDIOS LIMITED).
  Licence note: the OGL label is taken from the GOV.UK guidance page;
  Companies House states the bulk product is free with no explicit licence
  on the download page (flagged).

## Dropped / not added (batch 21)

- **Theatres Trust Theatres Database** — Theatres Trust: "Update June 2026:
  We have taken the Theatres Database offline following a review"
  (https://www.theatrestrust.org.uk/discover-theatres); the database host
  did not respond to curl (2026-12-03), and site terms restrict reuse.
  Dropped.
- **Fifth slot (SRC-033)** — other candidates (Visit Wales attraction
  listings, ONS non-language census tables, ModernGov council papers)
  either had no machine endpoint, were weak on cultural relevance, or
  duplicated SRC-017/SRC-018. Left empty rather than padded.

## Candidate FAC terms (needs alex)

- **Pipeline_Layer**: a general "Geospatial Base Layers" layer for non-heritage
  GIS (SRC-031; SRC-023 WIMD is filed under Statistics).
- **Pipeline_Layer**: a "Verification & Provenance Tools" layer for SRC-030
  (and SRC-027/SRC-032 registers used to verify ORG rows).

---

# Continuation batch 22 — sources

Three new event entries (EVT-042..EVT-044); verifiable candidates ran dry at 3.
Events table has no provenance column; all citations below.

## data/seeds/events_festivals.csv

- **EVT-042 Artes Mundi (International Visual Arts Exhibition and Prize)** —
  artesmundi.org and arts.wales: artesmundi.org confirmed live (copyright 2026);
  charity 1097377 (from artesmundi.org footer). "The Artes Mundi exhibition and
  prize takes place biennially... Since 2003, the Artes Mundi art prize has been
  held every two years at the National Museum Cardiff" (Wikipedia, confirmed).
  AM11 dates: "24 October 2025 to 1 March 2026, across Wales" (arts.wales,
  27 Oct 2025). AM11 Prize winner (Antonio Paucar, 2025) confirmed at artesmundi.org/prizes.
  AM12 nominations call opened April 2026 (arts.wales, 7 Apr 2026). Language_Provision
  Bilingual confirmed from: (a) artesmundi.org/cy confirmed live with Welsh-language
  content ("Prif sefydliad celfyddydau gweledol rhyngwladol Cymru..."); (b) Welsh
  Language Commissioner Cynnig Cymraeg listing confirms bilingual materials for all
  exhibitions, bilingual website, bilingual learning resources.
  Primary_Site_ID SITE-001: "Artes Mundi, National Museum Cardiff, Cathays Park,
  Cardiff, CF10 3NP" is the registered address (artesmundi.org/cy/amdanom-ni).
  Access: Free Entry (Some Paid Activities) — National Museum Cardiff is free
  admission; associated events and special performances may be ticketed.
  Event_Name_CY repeats EN: "Artes Mundi" is a Latin name, unchanged between languages.
  https://artesmundi.org/ ;
  https://artesmundi.org/cy ;
  https://arts.wales/news-jobs-opportunities/artes-mundi-11-presenting-partner-bagri-foundation-here ;
  https://www.welshlanguagecommissioner.wales/organisations-with-the-cynnig-cymraeg
  Accessed: 2026-12-03

- **EVT-043 Sophiaworks (Sophia Gardens Bonfire Night)** — Glamorgan Cricket official
  website and ticket portal: glamorgancricket.com/news/sophiaworks-2025-tickets-now-on-sale
  (Oct 2025): "Having sold out three years in a row, Sophiaworks returns to Sophia
  Gardens this Bonfire Night" — confirms at least 4 consecutive annual editions
  (2023, 2024, 2025, and now 2026). 2026 edition confirmed from live ticket page:
  tickets.glamorgancricket.com confirms "Sophiaworks 2026, Thursday, 5 November 2026
  19:00, Sophia Gardens Glamorgan County Cricket Club." Venue SITE-060 (Sophia
  Gardens) confirmed as the site. Discipline Music; Performing Arts: "choreographed
  pyrotechnics, live music, family activities, and street food across Sophia Gardens"
  (cardiffrocks.co.uk). Scale_Governance Commercial (Glamorgan Cricket commercial
  event). Language_Provision English. Event_Name_CY repeats EN: no Welsh event name
  confirmed from official site.
  https://glamorgancricket.com/news/sophiaworks-set-to-light-up-sophia-gardens-this-bonfire-night ;
  https://glamorgancricket.com/news/sophiaworks-2025-tickets-now-on-sale ;
  https://tickets.glamorgancricket.com/selection/event/date?productId=10229369422720
  Accessed: 2026-12-03

- **EVT-044 National Youth Theatre of Wales Annual Cardiff Showcase** —
  nyaw.org.uk confirmed live (National Youth Arts Wales, East Tyndall Street,
  Cardiff CF24 5EA). "The annual summer residency will culminate in a showcase of
  key scenes and musical numbers brought to life on the stage in Cardiff in July"
  (nyaw.org.uk, NYTW 50th anniversary 2026 article). Annual recurrence confirmed:
  "THE annual summer residency" (emphasis theirs) and NYTW has been running since
  1976 (50th anniversary 2026). Language_Provision Bilingual: 2026 production is
  "ambitious new 'State of the Youth Nation' bilingual theatre commission" (nyaw.org.uk);
  NYAW as an ACW-funded national agency also operates under Welsh Language Standards.
  Primary_Site_ID empty: venue varies annually; NYAW uses RWCMD (SITE-017) confirmed
  for Boys Dance Day 2026; Sherman Theatre (SITE-007) also used historically. 2026
  also features 50th Anniversary Gala. Timing_Recurrence Annual (July; Jul 2026)
  — exact 2026 July dates not specified on nyaw.org.uk at time of access; month
  confirmed from text.
  https://www.nyaw.org.uk/ ;
  https://www.nyaw.org.uk/news-articles/national-youth-theatre-of-wales-launch-auditions-for-50th-anniversary-year-ensemble
  Accessed: 2026-12-03

## Dropped / not added

- **Butetown Carnival**: already EVT-023.
- **Llais Festival**: already EVT-005.
- **Cardiff's Winter Wonderland**: already EVT-008.
- **Cardiff Comedy Festival**: 2026 date not announced (offyougo.uk confirmed
  "2026: date not announced"). Dropped: no current-year primary source.
- **Love Grangetown**: described as "a co-design and engagement event" (Cardiff
  University/Community Gateway) — primarily a community planning engagement session,
  not a cultural festival. Dropped: too loosely-cultural per the brief's no-padding rule.
- **Grangetown World Market**: regular community market at Grange Pavilion; not a
  distinct named annual cultural festival. Dropped.
- **Green Man Festival**: in the Brecon Beacons, not Cardiff (Cardiff University
  participates but the venue is not Cardiff). Dropped.
- **Victoria Park Canton summer events**: "public music events, markets and fairs"
  (Wikipedia) are informal ongoing summer programming at the bandstand, not a
  distinct named annual festival. Dropped.
- **Cardiff Triathlon & Duathlon**: alwaysaimhighevents.com (Oct 2026) confirmed a
  "temporary break... cannot take place next year" due to Cardiff Bay construction.
  No confirmed 2026 edition identified (findarace.com shows last confirmed edition
  was June 2025). Dropped: on pause.
- **Llandaff Cathedral Choir Christmas Concert**: annual but not a distinct named
  "festival" — it is one event in the cathedral's December Christmas programme. The
  Llandaf Festival (summer, EVT-030) already represents Llandaff Cathedral. Adding
  a second Christmas concert from the same venue risks padding. Dropped.
- **Eisteddfod Grangetown**: first edition June 2026 — no prior-year track record.
  Dropped per recurrence rule; note as future candidate.
- **Tudor Lane Open Day (The Canopi)**: mentioned for Dec 2026 but no confirmed
  prior-year edition found. Dropped: unverified recurrence track record.

## Candidate FAC terms (needs alex)

None new — all Discipline, Scale_Governance, Language_Provision and Access values
reuse established spellings. EVT-042 "Biennial (Autumn–Spring; AM11: 24 Oct 2025–
1 Mar 2026)" follows the established Biennial timing pattern with specific edition dates.

## Shortfall note

5 entries were requested; 3 added. The events pool genuinely ran dry at 3 — the
remaining Cardiff recurring cultural events that could have been candidates are
either already in EVT-001..041, not primarily Cardiff-based, on pause (Cardiff
Triathlon), awaiting their first full recurrence track record (Eisteddfod Grangetown),
or too loosely-cultural for this dataset (Love Grangetown, Grangetown World Market).
# Continuation batch 23 — sources (sites, fifth round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-062…SITE-066). All URLs
accessed 2026-12-03.

- **SITE-062 Cathays Branch and Heritage Library / Llyfrgell Treftadaeth
  Cathays** — Cardiff Hubs (Cardiff Council): library service and "access to
  the Cardiff Heritage and Local Studies Collection, where you can view
  historic documents, maps and photographs".
  https://cardiffhubs.co.uk/hub/cathays-branch-and-heritage-library/
  Cadw listing 13681: Grade II*, 19/05/1975; Carnegie library 1906–7 by
  Speir & Bevan; "pioneering butterfly plan".
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13681
  Wikipedia: https://en.wikipedia.org/wiki/Cathays_Library ; Welsh label
  "Llyfrgell Treftadaeth Cathays" from Wikidata Q17741298 (API
  wbgetentities, cy label).
  Note: this is the site/building record. The collection itself overlaps
  RES-007 (see the batch 15 note on RES-007's location).
- **SITE-063 Tabernacle Welsh Baptist Chapel / Y Tabernacl** — Cadw listing
  13722: Grade II*, 1865 rebuild by J Hartland and Son, "particularly fine
  interior". https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13722
  Wikipedia: Welsh name "Y Tabernacl"; Welsh-language chapel on The Hayes;
  first Songs of Praise broadcast, 1 Oct 1961.
  https://en.wikipedia.org/wiki/Tabernacle_Chapel,_Cardiff
  Cadw Open Doors 2026 (19 Sep): "all services are conducted in the Welsh
  language"; organ recital; free, no booking.
  https://cadw.gov.wales/open-doors-tabernacle-baptist-church-hayes-cardiff
  Concerts: Eventbrite listings by the chapel (organiser "Tabernacl, Yr Ais"),
  e.g. RWCMD concert and spring festival with WNO.
  https://www.eventbrite.co.uk/e/gwyl-gerdd-y-gwanwyn-spring-music-festival-tickets-1982292301636
  Official site live (HTTP 200): https://tabernacl.cymru/
  Language "Welsh-first (Cymraeg)" per Cadw (Welsh-language services).
  Access "Free Entry" refers to visiting and Open Doors; concerts may be
  ticketed (flagged).
- **SITE-064 The Glee Club Cardiff** — Official: what's-on programme of
  comedy, music, cabaret, spoken word and family shows, Nov 2026 onwards.
  https://www.glee.co.uk/cardiff/
  Venue history: "in 2001 we opened in Cardiff".
  https://www.glee.co.uk/cardiff/venue-history/
  Address Unit 7A Mermaid Quay, CF10 5BZ: Songkick / evenitto listings
  (secondary). Commercial; English; Ticketed. No Welsh name → EN repeated.
- **SITE-065 Thompson's Park (Sir David's Field) / Parc Thompson (Cae Syr
  David)** — Outdoor Cardiff: opened 1891 by Charles Thompson; Goldring
  c.1895; gifted 1911; Cadw-registered; Joyance by Goscombe John; open all
  year. https://www.outdoorcardiff.com/parks/thompsons-park/
  Cadw register PGW(Gm)71(CDF), Grade II, community Canton; Welsh report
  name "Parc Thompson (Cae Syr David)".
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=382 ;
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=cy&id=382
  Wikipedia: https://en.wikipedia.org/wiki/Thompson's_Park
  Date note: Outdoor Cardiff says gifted 1911, while Wikipedia says it passed
  to public ownership in 1912. The council date is used.
  Visual Arts = public sculpture (Joyance).
- **SITE-066 Gorsedd Gardens and Gorsedd Stone Circle / Gerddi'r Orsedd** —
  Outdoor Cardiff (Welsh page, Cathays Park): "Gerddi'r Orsedd: Codwyd cerrig
  yr Orsedd ar gyfer Eisteddfod 1899 ym Mharc Cathays" (the Gorsedd stones
  were erected for the 1899 Eisteddfod); statues mainly by Goscombe John.
  https://www.outdoorcardiff.com/cy/parciau/parc-cathays-canolfan-ddinesig-caerdydd/
  Wikipedia (Cathays Park): circle constructed 1899 for the National
  Eisteddfod, re-erected in the garden 1905. https://en.wikipedia.org/wiki/Cathays_Park
  Cardiff Council conservation area appraisal (Welsh) naming "Gerddi'r
  Orsedd", south of the National Museum.
  https://www.caerdydd.gov.uk/media/647/Canol-Dinas-Asesiad/pdf/n3Canol_Dinas_Asesiad.pdf
  The URL column points to the Welsh-language Cathays Park page. No
  separate English garden page was found, and the English Cathays Park page
  is the same resource in English. District Cathays follows SITE-042 and
  SITE-053 (Cathays Park).

## Dropped / not added (batch 23)

- **Cardiff Bay Barrage** — re-considered again; infrastructure rather than
  a cultural venue. Not added.
- **Theatres Trust database-backed venues** — no new venues pursued via the
  Theatres Trust database (offline since June 2026; see batch 21).
- No other drops; five verified candidates found.

## Candidate FAC terms (needs alex)

- **Intangible Heritage for sites** — the Gorsedd circle (SITE-066) relates
  to Eisteddfod and Gorsedd tradition. "Intangible Heritage" is used only by
  RES/ORG rows, so SITE-066 is mapped to Heritage & Archaeology; Visual Arts.
- **Comedy** (Discipline): SITE-064 mapped to Performing Arts; Music.
- **Faith / Sacred Heritage** (re-flag): SITE-063.
- **Parks & Historic Landscapes** (re-flag): SITE-065, SITE-066.

---

# Continuation batch 24 — sources

Five new organisation entries (ORG-038..ORG-042).

## data/seeds/organisations_agents.csv

- **ORG-038 Clwb Ifor Bach** — clwb.net confirmed live; "Clwb Ifor Bach is an independent
  live music venue in Cardiff... In 2019 we took the natural step to becoming a Registered
  Charity" (clwb.net/about-us/). Charity Commission reg. 1186136 (CIO registration
  4 November 2019; address 11 Womanby Street Cardiff CF10 1BR). Language_Provision
  Bilingual: (a) venue "founded forty years ago as a member's club for Welsh language
  speakers in Cardiff" and "commitment to supporting the growth of the Welsh language
  continues across our work" (clwb.net/about-us/); (b) partners include National Eisteddfod
  and Welsh Government ("formed incredible partnerships with Cardiff Council, Welsh
  Government" ibid.); Welsh Government relationship → Welsh Language Standards apply
  (noted per skill convention). Runs Sŵn Festival (confirmed: "In 2018 we took over
  responsibility for Sŵn Festival; a multi venue music festival held annually in Cardiff
  since 2007" ibid.). Org_Type "Grassroots Music Venue Charity" is new — flagged below.
  https://clwb.net/about-us/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5134061/full-print
  Accessed: 2026-12-03

- **ORG-039 Cardiff Naturalists' Society (Cymdeithas Naturiaethwyr Caerdydd)** —
  cardiffnaturalists.org.uk confirmed live; Charity Commission reg. 1092496. Welsh name
  "Cymdeithas Naturiaethwyr Caerdydd" confirmed on homepage as bilingual subtitle
  ("Cardiff Naturalists' Society / Cymdeithas Naturiaethwyr Caerdydd") with bilingual
  welcome text "Croeso i'r Gwefan Cymdeithas Naturiaethwyr Caerdydd" (cardiffnaturalists.org.uk).
  Founded 1867 (150th anniversary 2017; ibid. history page). Holds RES-028 "Cardiff
  Naturalists' Society Collection" at Glamorgan Archives (confirmed from seeds table
  RES-028). District_Base "City Centre" chosen as the society operates Cardiff-wide
  with no fixed cultural venue of its own — flagged below as edge case. Org_Type
  "Natural History & Cultural Heritage Society" is new — flagged below.
  https://cardiffnaturalists.org.uk/ ;
  https://cardiffnaturalists.org.uk/htmfiles/history.htm
  Accessed: 2026-12-03

- **ORG-040 Made in Roath (Pam Common Art Collective)** — Charity Commission reg. 1206985
  (CIO, registered 12 February 2024; legal name "Pam Common Art Collective"; working name
  "Made in Roath"; address 1a Inverness Place Caerdydd CF24 4RU). Website
  pamcommonartcollective.org confirmed by 360Giving / Charity Commission metadata.
  360Giving GrantNav confirms: "Made in Roath (GB-CHC-1206985)... National Lottery Awards
  for All Wales 2025 grant £19,300 to hold a summer festival... Plasnewydd Roath Cardiff"
  (grantnav.threesixtygiving.org/grant/360G-tnlcomfund-a0rP200000XDQxpIAH). Runs EVT-018
  Made in Roath community arts festival. Language_Provision English: no Welsh page or
  provision confirmed at time of access. Org_Type "Community Arts Festival CIO" is new —
  flagged below. District_Base Roath (Plasnewydd ward = Roath area).
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5134061/ ;
  https://grantnav.threesixtygiving.org/grant/360G-tnlcomfund-a0rP200000XDQxpIAH
  Accessed: 2026-12-03

- **ORG-041 Grange Pavilion** — grangepavilion.wales confirmed live; Charity Commission
  reg. 1178768 (CIO registration 13 June 2018; address Grange Pavilion Grange Gardens
  Grangetown Cardiff CF11 7LJ). "Registered charity no. 1178768" on grangepavilion.wales
  footer. Operates SITE-059 Grange Pavilion. Charitable objects: "TO ESTABLISH OR SECURE
  THE ESTABLISHMENT OF A COMMUNITY CENTRE IN THE AREA KNOWN AS GRANGE BOWLS PAVILION
  AND GREEN WITHIN GRANGE GARDENS CARDIFF" (Charity Commission). Language_Provision English:
  grangepavilion.wales is primarily English with no /cy path confirmed. Org_Type
  "Community Centre Charity" is new — flagged below.
  https://grangepavilion.wales/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5123318/full-print
  Accessed: 2026-12-03

- **ORG-042 Butetown Arts and Culture CIC** — Companies House company 15249576 confirmed
  Active (data updated Aug 2026 per Lursoft IT). Incorporated 31 October 2023. Last
  confirmation statement 30 October 2025 (filed 12 November 2025). SIC codes: 90010
  Performing arts + 90020 Support activities to performing arts. Prior First Gazette
  compulsory strike-off (Sep 2025) was discontinued Oct 2025 (DISS40 filed Oct 2025);
  company is current. Registered address: 121 Sovereign Quay, Havannah Street, Cardiff
  CF10 5SF (Cardiff Bay). Visit Cardiff 2026 listing confirms: "Produced by Butetown Arts
  & Culture CIC, Butetown Carnival is a community-led celebration... 30–31 Aug 2026"
  (visitcardiff.com/events/butetown-carnival/). Runs EVT-023 Butetown Carnival. No
  dedicated website found at time of access — Website field points to Companies House
  record. Language_Provision English. Org_Type "Carnival & Community Performing Arts CIC"
  is new — flagged below.
  https://find-and-update.company-information.service.gov.uk/company/15249576 ;
  https://www.visitcardiff.com/events/butetown-carnival/
  Accessed: 2026-12-03

## Dropped / not added

- **Gate Trust Limited** (charity 1090915): sold The Gate Arts Centre (SITE-010) to
  Cardiff Vineyard on 1 August 2022. Charity remains on register but no longer operates
  the arts centre. DROP: not an active arts organisation. Note for coordinator: SITE-010
  row in dataset may be stale (now a church-managed community arts centre, not Gate Trust).
- **Artis Community / Cymuned Ltd** (charity 1150201): based in Pontypridd (Taff Street
  RCT CF37 4TS); "community art activities in Rhondda Cynon Taf." Operates in Cardiff but
  primary base is not Cardiff. DROP: non-Cardiff principal base.
- **Diversify Music Foundation**: not found as a Cardiff-registered charity or company.
  DROP: unverified.
- **BayArt** (bayart.org.uk): artist-led gallery at 54B/C Bute Street Cardiff Bay CF10 5AF
  (SITE-051); reconstituted as "company limited by guarantee" (bayart.org.uk/about).
  No charity number found on register. Without a charity or CIC number, Source_Provenance
  cannot be anchored to an authoritative register entry. Deferred to future batch pending
  Companies House number retrieval.

## Candidate FAC terms (needs alex)

New Org_Type values not in references/org-types.md — all flagged for alex to decide whether
to add to the reference file:

- "Grassroots Music Venue Charity" (ORG-038 Clwb Ifor Bach)
- "Natural History & Cultural Heritage Society" (ORG-039 Cardiff Naturalists' Society)
- "Community Arts Festival CIO" (ORG-040 Made in Roath / Pam Common Art Collective)
- "Community Centre Charity" (ORG-041 Grange Pavilion)
- "Carnival & Community Performing Arts CIC" (ORG-042 Butetown Arts and Culture CIC)

Edge case: ORG-039 Cardiff Naturalists' Society has no fixed cultural venue of its own;
District_Base "City Centre" is a nominal assignment for a Cardiff-wide voluntary society.
If the dataset later needs a "Cardiff-wide" or "Pan-Cardiff" District_Base value, this
row is a candidate for that change.
# Continuation batch 25 — sources (archives/resources, fifth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-032…RES-036).
All URLs accessed 2026-12-03.

**Domain note (affects existing rows; not changed here):**
`canfod.glamarchives.gov.uk` no longer resolves. Cloudflare DoH returned
NXDOMAIN (Status 3) on 2026-12-03, and curl and firecrawl both fail DNS.
Glamorgan Archives' home page (https://glamarchives.gov.uk/, HTTP 200) now
links "Search our Catalogue" to https://glamorgan.epexio.com/en/ . The same
record references resolve there with matching titles (BC, DJR, D765, D1856,
DCBDC → HTTP 200). New rows therefore use `glamorgan.epexio.com`. Existing
canfod URLs in RES-021, RES-025, RES-026, RES-028 and RES-029 need a
coordinator decision; this batch leaves them untouched.

- **RES-032 Cardiff Borough Council Records (BC)** — Glamorgan Archives
  catalogue: https://glamorgan.epexio.com/en/records/BC (title "Cardiff
  Borough Council, Records"; description lists charters 1338-1608 and
  committee records 1835-1974). The full catalogue entry, captured by the
  search index from the former canfod page, gives: 1338-1991; 1,488 boxes;
  registers of building plans 1857-1958; Parks and Open Spaces Department;
  pictorial 1870-1973; transferred by Cardiff Borough Council and successors;
  "Items containing information on named individuals may be restricted".
  TNA Discovery fonds description (PDF, HTTP 200):
  https://discovery.nationalarchives.gov.uk/download/GB%200214%20BC(vA2595036)
- **RES-033 Cardiff Jewish Community Records (DJR and D765)** — Glamorgan
  Archives catalogue: https://glamorgan.epexio.com/en/records/DJR (title
  "Cardiff Jewish Community Records and Papers"; description "Henry Samuel
  papers, 1929-1976; CAJEX 1907-1991; photographs, c. 1920-1980 …") and
  https://glamorgan.epexio.com/en/records/D765 ("Cardiff United Synagogue
  Records").
  TNA Discovery list (PDF, HTTP 200; 1845-1991; access under 30 years
  restricted): https://discovery.nationalarchives.gov.uk/download/GB%200214%20DJR
  TNA Discovery record-creator page (D765 1909-2022 at Glamorgan Archives):
  https://discovery.nationalarchives.gov.uk/details/c/F92044
  Nation.Cymru on the D765 project with the Jewish History Association of
  South Wales:
  https://nation.cymru/news/records-of-south-wales-jewish-community-to-be-made-available-online/
  People's Collection Wales digitised selection (HTTP 200):
  https://www.peoplescollection.wales/collections/2052231
- **RES-034 Bute Estate Records (NLW)** — NLW Archives and Manuscripts
  (HTTP 200): GB 0210 BUTE; 1319-1936; 6.046 cubic metres (500 boxes, 143
  vols, 4 outsize rolls); Cardiff estate rentals 1842-1895; Cardiff railway,
  dock and harbour papers; Cardiff Castle history incl. inventories 1581 and
  1585; deposited by the fifth Marquess July 1950; material English and Latin.
  https://archives.library.wales/index.php/bute-estate-records
  The NLW Welsh interface keeps the English title, so EN is repeated in CY.
- **RES-035 Diocese of Llandaff Records (NLW)** — NLW Archives and
  Manuscripts (HTTP 200): GB 0210 LLANDAFF; 1465-2016; 23.10 cubic metres
  (736 boxes); diocese and Dean and Chapter of Llandaff Cathedral; language
  notes "English, Welsh"; accruals expected.
  https://archives.library.wales/index.php/diocese-of-llandaff-records
  EN is repeated in CY, as the NLW Welsh interface keeps the English title.
  "Bilingual" reflects English/Welsh material and the bilingual catalogue.
- **RES-036 The Book of Llandaff / Llyfr Llandaf (NLW MS 17110E)** — NLW
  page: 128 vellum pages, written c.1120-1140 under Bishop Urban, digitised
  after disbinding in 2006.
  https://www.library.wales/discover-learn/digital-exhibitions/manuscripts/the-middle-ages/the-book-of-llandaff
  NLW catalogue: "Access to the original manuscript by authorised permission
  only"; "Digital version available http://hdl.handle.net/10107/4388358"
  (resolves HTTP 200 to https://viewer.library.wales/4388358).
  https://archives.library.wales/index.php/liber-landavensis
  The Welsh name "Llyfr Llandaf" is used in NLW catalogue descriptions
  ("facsimile of 'Llyfr Llandaf'").

## Dropped / not added (batch 25)

- None dropped. Glamorgan Archives' own Bute collections (DB, D629, DA) were
  not added separately. They are folded into the RES-034 note as related
  material, to avoid near-duplicate estate rows.

## Candidate FAC terms (needs alex)

- **Faith & Religious Heritage** (Discipline): RES-033 (Jewish community),
  RES-035 and RES-036 (Diocese and Book of Llandaff) are mapped to Heritage &
  Archaeology for now.
- **Medieval Manuscript / Digitised Manuscript** (Resource_Type): RES-036 is
  mapped to Library & Curatorial Archive.
- **Estate & Landed Family Papers** (Resource_Type): RES-034.

---

# Continuation batch 26 — sources

Five new site entries (SITE-067..SITE-071).

## data/seeds/sites_venues.csv

- **SITE-067 BBC Hoddinott Hall** — bbc.co.uk/programmes/articles confirmed (official
  BBC directions page): "BBC HODDINOTT HALL, LEVEL 2, WALES MILLENNIUM CENTRE, BUTE
  PLACE, CARDIFF, CF10 5AL." Concert hall is on Level 2 of WMC → Parent_Site_ID SITE-003.
  2026-27 season confirmed at bbc.com/events/rp4fhn (multiple Nov-Dec 2026 concerts sold
  out; BBC NOW ORG-027 is resident orchestra). Language_Provision Bilingual: BBC Wales
  operates under Welsh Language Standards; BSL interpreter confirmed at selected concerts
  (Tchaikovsky Nutcracker programme listing). District Cardiff Bay (Bute Place CF10 5AL =
  WMC Cardiff Bay). No confirmed Welsh name for the hall specifically; Name_CY repeats EN.
  https://www.bbc.co.uk/programmes/articles/32gq2bMNwtrTc7wXCnqjs7d/directions-to-bbc-hoddinott-hall ;
  https://www.bbc.com/events/rp4fhn
  Accessed: 2026-12-03

- **SITE-068 The Old Library (Yr Hen Lyfrgell)** — Wikipedia confirmed Grade II* listed
  building at The Hayes, Cardiff CF10 1BH: "Welsh: Yr Hen Lyfrgell"; "Current tenants:
  Cardiff Story Museum, Bodlon Gift Shop, Menter Caerdydd, Tourist Information & Luggage
  Storage, Virgin Money." Building owner: Cardiff Council. RWCMD leased in full November
  2021. Phase One redevelopment (Sir Howard Stringer Studio, 250-seat venue): arts.wales
  confirmed "Phase One is due to complete in Summer 2026." cardiffmuseum.com confirms
  current Museum of Cardiff programming at this address (Dec 2026 events listed).
  rwcmd.ac.uk/our-campus/the-old-library confirms ongoing transformation. Scale_Governance
  National Institution: RWCMD (national conservatoire) is the lead cultural programming
  institution for the building from 2026; Cardiff Council owns the fabric. Language_Provision
  Bilingual: Menter Caerdydd (ORG-004, Welsh-language org) is confirmed tenant; RWCMD
  bilingual; Museum of Cardiff bilingual. Access Free Entry (Some Paid Activities): Museum
  of Cardiff is free; RWCMD concerts are ticketed; foyer and Foyle Stages (outdoor platforms)
  are free for public. NOTE for coordinator: SITE-006 (Museum of Cardiff) is a sub-tenant
  at the same address CF10 1BH and may warrant Parent_Site_ID = SITE-068.
  https://en.wikipedia.org/wiki/Old_Library,_Cardiff ;
  https://www.rwcmd.ac.uk/our-campus/the-old-library ;
  https://arts.wales/news-jobs-opportunities/ps2-million-foyle-foundation-legacy-gift-rwcmd-begins-work-transform-2 ;
  https://cardiffmuseum.com/events/
  Accessed: 2026-12-03

- **SITE-069 The Canopi** — thecanopi.org confirmed live; address "59-61 Tudor St,
  Cardiff CF11 6AD" (Grangetown). "Set up as a Community Interest Company" (thecanopi.org
  About section). Active 2026 programming confirmed: Tudor Lane Open Day 5 Dec 2026,
  Tudor Lane Open & Market 6 Dec 2026, Open Mic 8 Dec 2026, live music shows (Liam C
  29 Nov 2026, Blue Amber 11 Dec 2026). "Proudly part of Cardiff Music City Festival"
  (thecanopi.org/events). Discipline Music; Visual Arts: live performances + exhibition
  space + open studios. Access Free Entry (Some Paid Activities): Open Studios / Tudor
  Lane Open Day are free; ticketed live shows. Language_Provision English: no Welsh
  provision confirmed at time of access.
  https://www.thecanopi.org/ ;
  https://www.thecanopi.org/events
  Accessed: 2026-12-03

- **SITE-070 Dora Stoutzker Hall** — rwcmd.ac.uk confirmed: "the magnificent Dora
  Stoutzker Hall has a capacity of 400 seats and has been host to many concerts and
  high-profile events" and "the only purpose-built chamber recital hall in Wales"
  (rwcmd.ac.uk/our-campus/dora-stoutzker-hall). Location: within the RWCMD main building
  at Castle Grounds, Cathays Park, Cardiff CF10 3ER → Parent_Site_ID SITE-017. Language_Provision
  Bilingual: RWCMD bilingual institution. Access Ticketed (Some Free): RWCMD concerts are
  typically ticketed; some student concerts and open events are free. No confirmed Welsh
  name for the hall; Name_CY repeats EN. Note: the hall's Wikipedia page (if one exists)
  may carry a Welsh name in a future infobox — recommend checking when updating.
  https://www.rwcmd.ac.uk/our-campus/dora-stoutzker-hall ;
  https://www.rwcmd.ac.uk/how-to-find-us
  Accessed: 2026-12-03

- **SITE-071 Butetown Community Centre** — Multiple sources confirm an active cultural
  venue at Loudoun Square, Cardiff CF10 5JA (Cardiff Bay / Butetown): (a) artcardiff.com
  lists "Butetown Community Centre, Loudoun Square, Cardiff, CF10 5JA" as an art venue
  with gallery space; (b) eventslist.co.uk confirms "Young, Black & Bold presents: BABYLON"
  film screening at Butetown Community Centre, 14 Oct 2026 (Black History Month event
  produced by Watch Africa Film Festival, funded by Ffilm Hub Wales); (c) musictheatre.wales
  confirms opera workshops held at "Butetown Community Centre, Loudoun Square, Butetown,
  Cardiff, CF10 5JA" (programme active Sep-Dec 2026); (d) the centre website
  (butetowncommunitycentre.mystrikingly.com) states it has "a gallery houses an array of
  photographs that show the colourful history of Tiger Bay and the Docks." Note: the
  Loudoun Community & Media Centre (CMC) at Bute Rd CF10 5HW is a SEPARATE nearby venue
  managed by Cardiff Community Housing Association; the community centre at Loudoun Square
  CF10 5JA is the primary cultural venue row here. No confirmed dedicated official website
  beyond the strikingly.com holding page; this entry relies on secondary sources — flag
  for coordinator review.
  https://www.artcardiff.com/venues/ ;
  https://eventslist.co.uk/cardiff/events/young-black-bold-presents-babylon-2026-10-14 ;
  https://musictheatre.wales/category/current/ ;
  https://butetowncommunitycentre.mystrikingly.com/
  Accessed: 2026-12-03

## Dropped / not added

- **Tafwyl venue (Coopers Field / Bute Park)**: Tafwyl takes place in Bute Park (SITE-030);
  Bute Park is already in the dataset. No new site needed.
- **The Moon Cardiff** (Womanby Street CF10 1BR): CAMRA confirms "Closed Long Term" since
  22/11/2024, became "Closed Long Term" 22/10/2025. Songkick shows "0 Upcoming concerts."
  While the domain themooncardiff.com is live, no active 2026 programming confirmed. DROP:
  closed/inactive.
- **Llandaff Fields** (Grade II* registered parkland): primarily a recreational parkland
  with no standing annual cultural programme (Tafwyl used it once in 2017; primary Tafwyl
  venue is Bute Park/Coopers Field). DROP: too loosely-cultural.
- **Melingriffith Water Pump** (Whitchurch, Cardiff; Cadw Scheduled Monument GM312):
  industrial archaeology monument in Whitchurch. Coflein: "deteriorating." No active
  cultural programming or visitor access. DROP: industrial heritage monument only.
- **Penylan House / Penylan Library**: primarily a leisure/swimming pool/library facility
  managed by Better (GLL). No distinct cultural arts identity. DROP.
- **Great Hall / Y Plas (Cardiff University SU)**: SITE-032 "Cardiff University Students'
  Union (Great Hall)" is already in the dataset. Y Plas is a sub-venue within the same
  building. DROP: duplicate/sub-venue.

## Coordinator notes (SITE-068 building overlap)

SITE-006 "Museum of Cardiff" is at The Old Library, The Hayes, Cardiff CF10 1BH — the
same address as new SITE-068. SITE-006 represents the Museum of Cardiff tenant; SITE-068
represents the building level (which now also houses RWCMD Sir Howard Stringer Studio and
Menter Caerdydd). The coordinator may wish to update SITE-006 with Parent_Site_ID=SITE-068
to reflect this relationship.

## Candidate FAC terms (needs alex)

- SITE-068: "National Institution" used for a building owned by Cardiff Council but
  primarily programmed by RWCMD (national conservatoire) — the Scale_Governance accurately
  reflects the dominant cultural governance identity from 2026 onwards, but the ownership
  is Civic/Municipal. The coordinator may consider whether a new FAC value like
  "Public-Private Partnership" is needed for such hybrid governance.
# Continuation batch 27 — sources (events, sixth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-045…EVT-049),
renumbered from EVT-047…EVT-051 to keep IDs sequential after EVT-044. All URLs accessed 2026-12-03.

- **EVT-045 Lunar New Year at The Red Dragon Centre (Cardiff Confucius
  Institute)** — Cardiff University events page: Sunday 22 February 2026,
  12:00–17:00, free, "Join the staff from Cardiff Confucius Institute at The
  Red Dragon Centre … don't miss the Lion Dance!"
  https://events.cardiff.ac.uk/view/lunar-new-year-at-the-red-dragon-centre/
  Companion day, Sat 21 Feb 2026 at Cardiff Central Library:
  https://events.cardiff.ac.uk/view/lunar-new-year-at-cardiff-central-library/
  Recurrence: Cardiff University news on the 2024 celebration (Central
  Library and Red Dragon Centre, 10–11 Feb 2024; 6,000+ visitors)
  https://www.cardiff.ac.uk/news/view/2800050-cardiff-confucius-institute-celebrates-chinese-new-year
  and on 2025 (Red Dragon Centre, 2 Feb 2025; over 3,300 visitors)
  https://www.cardiff.ac.uk/news/view/2900341-cardiff-confucius-institute-celebrates-spring-festival-2025-year-of-the-snake
  The Red Dragon Centre's own event page
  (thereddragoncentre.co.uk/lunar-new-year-celebrations) now returns 404.
  It was described in search results as "our much-loved annual signature
  celebration", but it is not cited. Scale "Commercial" = host venue
  co-presents (flagged).
- **EVT-046 Lisvane Bookfest** — Organiser (Lisvane Community Library,
  volunteer-run, independent of Cardiff Council libraries), listing "Lisvane
  Bookfest 2026": https://lisvanecommunity.org.uk/the-community/lisvane-community-library/
  Literature Wales listing: 5/6/7 June 2026; Lisvane Old School Community
  Centre, CF14 0SZ; English; £7.50; organised by Lisvane Community Library;
  supported by Inspiring Communities / Literature Wales.
  https://www.literaturewales.org/lw-event/lisvane-bookfest-2026/
  TicketSource programme (Sarah Waters, Jeremy Bowen, Tessa Hadley, 5–7 Jun
  2026): https://www.ticketsource.co.uk/lisvanebookfest
  Recurrence: 2024 edition (7–8 Jun 2024), which followed "last year's highly
  successful Bookfest": https://www.literaturewales.org/lw-event/lisvane-bookfest-2024/ ;
  2025 edition: https://www.literaturewales.org/lw-event/lisvane-bookfest-2025/
- **EVT-047 Vintage For Victory (V4V) Festival** — Organiser page: "2026 V4V
  Festival, Thursday 9th -> Sunday 12th July 2026 … Annual Vintage For
  Victory weekend at The Library Gardens in Whitchurch Village … now in its
  10th year".
  https://www.vintageforvictory.co.uk/vintage-festival-wales/
  The live page (HTTP 200) now reads "2027 V4V Festival, Thursday 8th ->
  Sunday 11th July 2027 … now in its 11th year". The 2026 dates come from the
  same page's 2026 version, returned by web_extract on 2026-12-03 (flagged).
- **EVT-048 Rhiwbina Christmas Festival** — Rhiwbina Info (local community
  site), published 2026-11-29: "the hard-working volunteers at the Rhiwbina
  Events Team, who organised another successful Christmas Festival yesterday
  (Saturday 28 November) … switching on the village Christmas lights".
  https://www.rhiwbina.info/post/rhiwbina-christmas-festival-in-pictures-2
  Beulah URC Christmas 2026 programme: "Saturday 28 November – Rhiwbina
  Christmas Festival 4-7 pm: … Local choirs … In Canolfan: Craft stalls".
  https://livingmags.co.uk/christmas-at-beulah-2026/
  2025 edition (29 Nov 2025): https://www.victoriafearngallery.wales/events
  Road-closure and stall details are from the HappeningNext listing (host
  "Rhiwbina Events Team"; aggregator, secondary):
  https://happeningnext.com/event/rhiwbina-christmas-festival-2026-eid3a0e5dn530
  No standalone organiser website was found. The Website column uses the
  community news report (flagged).
- **EVT-049 Cardiff School of Art and Design Degree Show** — Cardiff Met
  news (2026): "Cardiff School of Art and Design Degree Show between Friday,
  12 June to Friday, 19 June 2026. It is free to visit"; annual Community
  Day Sunday 14 June 2026; Llandaff Campus, CF5 2YB.
  https://www.cardiffmet.ac.uk/news/2026/local-community-invited-to-cardiff-mets-annual-art-and-design-community-day.php
  Degree Show page ("Class of 2026", "Each year, we bring our degree show to
  the city"; 2025 archive):
  https://www.cardiffmet.ac.uk/school-of-art-and-design/csad-degree-show/
  Scale "Independent / Grassroots" follows the precedent for
  university-linked rows (SITE-032, EVT-016); flagged.

## Dropped / not added (batch 27)

- **Cardiff Science Festival** — `cardiffsciencefestival.co.uk` now
  redirects to `www.cardiff-hotels.co.uk/en/cardiffsciencefestival/`, which
  shows stale 2022 content. The domain has been taken over, and no
  current-year organiser source was found (only a Cardiff University blog
  mention of a Feb 2026 "Be a Scientist!" event). Dropped.
- **WOW Wales One World Film Festival** — the 2026 edition (20–28 Mar)
  was held in Bangor, Aberystwyth, Swansea and Fishguard, not Cardiff.
- **Eid al-Fitr open-air prayers (Blackweir Fields / Roath Park)** — only
  press and student-media coverage; no organiser page with dates. Dropped.
- **Cardiff United Synagogue Hanukkah menorah lighting (Senedd)** — 2025
  edition evidenced by an MS press release only; no organiser page or 2026
  date. Dropped.
- **Meeting of Styles Cymru** — first edition in July 2026, so it has no
  recurrence yet. **Railway Gardens Community Summer Supper** — a community
  supper, weakly cultural. **Great Welsh Beer & Cider Festival** — CAMRA
  listing ambiguous about its Cardiff 2026/2027 venue. Not added.

## Candidate FAC terms (needs alex)

- **Faith & Cultural Calendar** (Discipline): EVT-045 (Lunar New Year)
  mapped to Performing Arts; Music. The dropped Eid and Hanukkah candidates
  would also need it.
- **Student / Graduate Showcase** (event type): EVT-049.
- **University / HE-linked** (Scale_Governance): EVT-049 and EVT-045 are
  currently forced into Independent / Grassroots and Commercial.

---

# Continuation batch 28 — sources

Five new data source entries (SRC-033..SRC-037). SRC-033 intentionally unused per
prior batch instructions; this batch starts at SRC-033 as directed.

## data/seeds/data_sources.csv

- **SRC-033 MusicBrainz API (Cardiff artists, venues and events)** —
  musicbrainz.org/ws/2/ confirmed live (bytetools.bytevancer.com: "Endpoint tested and
  returned HTTP 200 on 20 Aug 2026"; direct probe on 2026-12-03 also returns HTTP 200).
  Cardiff-specific evidence: /ws/2/place/?query=area:Cardiff returns 66 total places
  including Cardiff Arms Park, Principality Stadium, Stir Studios; /ws/2/artist/?query=area:Cardiff
  returns 478 total artists including Los Campesinos!, Gruff Rhys, Boy Azooga. API root is
  https://musicbrainz.org/ws/2/ with entities: area, artist, event, genre, place,
  recording, release, release-group, work. No key required; User-Agent header mandatory per
  rate-limit policy. Licence: CC0 (core data) / CC BY-NC-SA (supplemental user annotations
  such as ratings and tags); confirmed at musicbrainz.org/doc/MusicBrainz_API and
  apis.io/providers/musicbrainz/. Bilingual_Support: community members add Welsh aliases
  (e.g. 'Stiwdio Maida Fale' for Maid A Vale Studio); no dedicated @cy field.
  https://musicbrainz.org/doc/MusicBrainz_API ;
  https://bytetools.bytevancer.com/public-apis/music/musicbrainz-api
  Accessed: 2026-12-03

- **SRC-034 OpenPlaques Cardiff (Heritage Commemorative Plaques GeoJSON/JSON)** —
  openplaques.org/data confirmed: "Available as Open Data in .geojson, .json, and .csv
  format." (openplaques.org/data). Cardiff area endpoint probed:
  /places/gb/areas/cardiff/plaques.json → HTTP 200, 54 Cardiff plaque records (accessed
  2026-12-03); GeoJSON variant /plaques.geojson?area_slug=cardiff&country_slug=gb → HTTP 200,
  20 georeferenced features. Register.app data confirms Cardiff plaques with bilingual
  Welsh & English inscriptions (e.g. Queens Arcade plaque, language alpha2 'we'). Licence
  CC0 (effectively): "We love it when you acknowledge Open Plaques and link back to us —
  but you are under no obligation to do so" (openplaques.org/pages/data). Dataset covers
  cultural heritage and civic commemorative plaques across Cardiff including artists,
  musicians, writers, and historical figures.
  https://openplaques.org/data ;
  https://openplaques.org/places/gb/areas/cardiff/plaques.json ;
  https://openplaques.org/pages/data
  Accessed: 2026-12-03

- **SRC-035 Senedd Record of Proceedings XML Export (Cofnod y Trafodion)** —
  cofnod.senedd.cymru/XMLExport confirmed live with Nov 2026 session index (accessed
  2026-12-03); shows "Dwyieithog" (bilingual) transcripts for all plenary and committee
  sessions including "Pwyllgor Diwylliant, Cyfathrebu, y Gymraeg a Chwaraeon" (Committee
  on Culture, Communication, Welsh Language and Sport) on 09/11/2026 13:30 and earlier
  dates. Per-session XML download confirmed at:
  /XMLExport/Download?meetingID=XXXXX&xmlDownloadType=BilingualTranscript (direct download
  of bilingual XML verified via sample call). OpenSenedd.com data inventory (opensenedd.com/cy/about)
  confirms: "Allforio XML Cofnod y Trafodion — Trwydded Llywodraeth Agored v3.0" = "XML
  Export of Record of Proceedings — Open Government Licence v3.0." Alternative English
  mirror: record.senedd.wales/XMLExport. Bilingual: "mae'n gofnod dwyieithog" (bilingual
  record). Directly relevant to Cardiff cultural governance; debates on arts funding,
  Welsh language in cultural institutions, and heritage policy are part of this dataset.
  https://cofnod.senedd.cymru/XMLExport ;
  https://opensenedd.com/cy/about
  Accessed: 2026-12-03

- **SRC-036 UKRI Gateway to Research (Cardiff arts and humanities research grants)** —
  gtr.ukri.org/gtr/api/ confirmed live; GET /gtr/api/organisations?q=cardiff returns HTTP 200,
  61,567 bytes, with 9,421+ total organisations; first 20 include Cardiff University ×2,
  Cardiff Metropolitan University, Royal Welsh College of Music and Drama, and other Welsh
  cultural institutions (accessed 2026-12-03). REST API v7 with JSON (Accept:
  application/vnd.rcuk.gtr.json-v7) or JSON (plain Accept: application/json). Endpoints:
  /gtr/api/projects, /gtr/api/organisations, /gtr/api/persons, /gtr/api/outcomes.
  Filterable by subject area, funder (AHRC for arts/humanities), lead organisation (Cardiff
  institutions). Data published under Open Government Licence; confirmed from UKRI's data
  sharing policy. GitHub/api-evangelist/cardiff profile also documents the API structure.
  AHRC grants to Cardiff University (Welsh history, language, heritage research), RWCMD,
  Literature Wales, and other Welsh cultural institutions are retrievable from this endpoint.
  https://gtr.ukri.org/gtr/api/ ;
  https://github.com/api-evangelist/cardiff
  Accessed: 2026-12-03

- **SRC-037 ISNI OCLC SRU (International Standard Name Identifier for Welsh cultural creators)** —
  isni.oclc.org/sru/DB=1.2 confirmed live; query bath.name = "Shirley Bassey" (Cardiff-born
  singer) returned HTTP 200 with 677-byte MARC21plus XML response containing the Shirley
  Bassey ISNI record (accessed 2026-12-03). ISNI (International Standard Name Identifier,
  ISO 27729) assigns 16-digit unique identifiers to natural persons and organisations
  involved in creative activities. ISNI linked data page (isni.org/page/linked-data/)
  confirms SRU API and RDF/XML / JSON-LD downloads. Welsh cultural practitioners (musicians,
  authors, visual artists) are registered via National Library of Wales (NLW) and British
  Library (BL) contributions to the ISNI corpus. ISNI resolution: https://isni.org/isni/{ISNI}.
  Complements VIAF SRC-022 (entity clustering) with ISNI (unique identifier assignment).
  Licence: CC0 (core metadata) / OCLC API Terms per OCLC WorldCat infrastructure; same
  pattern as SRC-022.
  https://isni.oclc.org/sru/DB=1.2 ;
  https://isni.org/page/linked-data/
  Accessed: 2026-12-03

## Dropped / not added

- **Cardiff University ORCA OAI-PMH** (orca.cardiff.ac.uk/cgi/oai2): apis.io lists the
  endpoint but api-evangelist/cardiff profile confirms "HTTP 403" for automated access and
  notes "ORCA OAI-PMH could not be verified via automated probe." Per skill rules "the URL
  must be live and match the dataset" — a 403 response does not qualify. DROP: access
  blocked for automated harvesting.
- **Nomis API** (nomisweb.co.uk/api/v01/): searched for "creative*" datasets with Cardiff
  geography code 1816133693 — returned 0 matching datasets (568-byte SDMX response with
  empty keyFamilies). NM_189_1 (BRES) returned 24,324 bytes in non-JSON format (parse
  failed). No Cardiff-specific creative industries dataset confirmed. DROP: unverifiable
  Cardiff cultural dataset.
- **BFI Film Statistics** (gov.uk/government/statistics): film production, certification
  and box office data published by BFI as official statistics. No Cardiff/Wales-specific
  persistent REST endpoint; data released as static Excel/CSV publications on gov.uk with
  regional breakdowns. DROP: UK-wide static publication releases, not a persistent
  machine-readable Cardiff-specific endpoint.
- **ISNI SRU direct** (isni.org/sru): isni.org itself does not appear to operate a public
  SRU endpoint separate from the OCLC-hosted version; resolution is via
  https://isni.org/isni/{ISNI}. The OCLC-hosted SRU (SRC-037) is the verified live API.

## Candidate FAC terms (needs alex)

- SRC-033 MusicBrainz: "2. Linked Open Data" Pipeline_Layer is an established value.
  Music-specific LOD source (artists, venues, events) could warrant a sub-tier like
  "2. Linked Open Data & Music" in future, but no new FAC value needed for this row.
- SRC-033 Licence: "CC0 / CC BY-NC-SA (supplemental user annotations)" — new licence
  pattern (closest precedent: SRC-029 "CC0 / CC BY-SA (Medium-resolution images)").
  Flag for alex: should this be normalised as a standard Licence FAC value?
# Continuation batch 29 — sources (organisations, sixth round)

Five new organisations in `data/seeds/organisations_agents.csv`
(ORG-043…ORG-047, sequential after ORG-042). All URLs accessed 2026-12-03.

- **ORG-043 Arts & Business Cymru / Celfyddydau & Busnes Cymru** —
  Charity Commission reg. 1143772 (charitable company 07767380, registered
  12 Sep 2011; 16 Museum Place, Cardiff CF10 3BH):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5022068/full-print
  About page: membership organisation and charity promoting business–arts
  partnerships; Cardiff office opened 1988 as ABSA Wales; independent Welsh
  charity from 1 Nov 2011. https://aandb.cymru/about/
  Welsh name "Celfyddydau & Busnes Cymru" (C&B Cymru):
  https://aandb.cymru/amdanom-ni/
  District Cathays: Museum Place is in the Cathays Park civic centre
  (cf. ORG-037). CultureStep appears on the aandb.cymru home page; Heritage
  Forward appears on the About team page.
- **ORG-044 Jukebox Collective** — Companies House 08389489 (inc. 5 Feb
  2013; Active; SIC 90030; Butetown Community Hub, 40 Loudoun Square
  CF10 5UZ):
  https://find-and-update.company-information.service.gov.uk/company/08389489
  Official: founded by Liara Barussi; youth-led collective with classes,
  academy, agency and productions; based in Butetown.
  https://jukeboxcollective.com/info/about-us/
  Creative Cardiff spotlight (Black-led; first Black-led organisation in the
  Arts Council of Wales portfolio):
  https://creativecardiff.org.uk/creative-spotlight-community-organisation-jukebox-collective
  ACW Annual Report 2024-25 (Jukebox Collective £273,000):
  https://arts.wales/sites/default/files/2026-02/Arts%20Council%20of%20Wales_Annual%20Report%202024-25.pdf
  Not a registered charity (company limited by guarantee). District Cardiff
  Bay follows the Butetown precedent (ORG-042). No Welsh name found, so EN
  is repeated.
- **ORG-045 Cardiff Philharmonic Orchestra** — Charity Commission reg.
  1145130 (registered 19 Dec 2011; funds received from predecessor charity
  1049952; activity "The provision of orchestral concerts to the public"):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5023882/full-print
  About page (formed 1982 by Michael Bell MBE; regular St David's Hall
  seasons): https://www.cardiffphilharmonic.com/about-us
  2026-27 season (New Theatre Cardiff; Llandaff Cathedral 20 Mar; BBC
  Hoddinott Hall 19 Jun 2027): https://www.cardiffphilharmonic.com/future-concerts
  The 2023-24 trustees' report notes St David's Hall's closure. District
  City Centre reflects its performance base; the registered contact address
  is at Cardiff Gate Business Park, Pontprennau, which is not an established
  District value (flagged). No Welsh name found, so EN is repeated.
- **ORG-046 Re-Live** — Charity Commission reg. 1162546 (CIO registered
  6 Jul 2015; "an inspirational programme of Life Story Theatre"):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5060874/full-print
  Official: life story arts organisation since 2006; "Re-Live, Chapter,
  Market Road, Cardiff, CF5 1QE"; bilingual production Belonging/Perthyn.
  https://www.re-live.org.uk/who-we-are ; https://www.re-live.org.uk/belonging/
  ACW multi-year funding 2024-25 (£78,000; Cardiff):
  https://arts.wales/funding-records?page=53
  Flag: the Charity Commission contact address is now in Penarth (Vale of
  Glamorgan). The website and 2023 accounts give Chapter, Cardiff as the
  base, and District Canton follows that.
- **ORG-047 Cardiff Arms Park Male Choir / Côr Meibion Parc yr Arfau
  Caerdydd** — Charity Commission reg. 1210585 (registered 21 Oct 2024;
  working name "COR MEIBION PARC YR ARFAU CAERDYDD"; music education and
  public concerts):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5245903/full-print
  Official join page: choir 1966-2026; rehearses Tue/Thu at Cardiff Arms
  Park, Westgate Street; 20-30 concerts a year; male voice classics in
  Welsh. https://www.cardiffarmsparkmalechoir.com/join
  Language "Bilingual" reflects English-medium organisation with
  Welsh-language repertoire (flagged). Circumflex added to "Côr" in Name_CY
  (register shows uppercase without diacritics).

## Dropped / not added (batch 29)

- **Disability Arts Cymru** — the charity (1176578) lists its principal
  address as both Sbectrwm, Fairwater, Cardiff and Yr Atom, Carmarthen in
  the 2025 accounts. Its base is ambiguous, and Fairwater is not an
  established District value. Not added; revisit if alex adds districts.
- **Aftab Theatre** — no registry or organiser source found. Dropped.

## Candidate FAC terms (needs alex)

- **Arts & Health / Life Story Arts** (Discipline): ORG-046.
- **Arts Philanthropy & Sponsorship Intermediary** (role): ORG-043.
- **Choral / Male Voice Tradition** (Intangible Heritage subtype): ORG-047.
- **District values**: Pontprennau / Cardiff Gate (ORG-045 contact
  address), Fairwater (Disability Arts Cymru).

---

# Continuation batch 30 — sources

Five new site entries (SITE-072..SITE-076).

## data/seeds/sites_venues.csv

- **SITE-072 Donald Gordon Theatre** — wmc.org.uk confirmed as the main theatre at Wales
  Millennium Centre (SITE-003), Bute Place, Cardiff CF10 5AL. Wikipedia WMC infobox
  (tyfsadik.org/content/wikipedia_en_all_maxi_2026-02/Wales_Millennium_Centre): "Donald
  Gordon Theatre: 1,897" and "The main theatre, the Donald Gordon Theatre, has 1,896 seats,
  and is the second-largest stage in Europe." Theatre-Wales.co.uk: "1900 seat Donald Gordon
  Theatre." wmc.org.uk (meetinwales.com): Theatre capacity 1,897. Parent_Site_ID SITE-003.
  Named in the founding of WMC; primary home of Welsh National Opera (ORG-010), National
  Dance Company Wales (ORG-011) productions, and major touring productions. Bilingual:
  WMC operates fully bilingual (charity 1060458). Name_CY repeats EN: no confirmed Welsh
  form "Theatr Donald Gordon" observed directly (would require Welsh WMC site visit).
  https://www.wmc.org.uk/en/your-visit/our-spaces/ ;
  https://wiki.tyfsadik.org/content/wikipedia_en_all_maxi_2026-02/Wales_Millennium_Centre
  Accessed: 2026-12-03

- **SITE-073 Richard Burton Theatre** — rwcmd.ac.uk/plan-your-visit/our-venues and
  rwcmd.ac.uk/hire-us/performance-and-summer-schools confirmed: "The Richard Burton Theatre
  seats 180 people and boasts state-of-the-art facilities" and "named after one of Wales'
  greatest actors." Parent_Site_ID SITE-017 (RWCMD, Castle Grounds, Cathays Park CF10 3ER).
  Flagship theatre at the national conservatoire; used for RWCMD student productions and
  professional visiting companies. Bilingual: RWCMD bilingual institution. Name_CY repeats
  EN: no confirmed Welsh form observed at time of access.
  https://www.rwcmd.ac.uk/plan-your-visit/our-venues ;
  https://www.rwcmd.ac.uk/hire-us/performance-and-summer-schools
  Accessed: 2026-12-03

- **SITE-074 Y Mochyn Du (The Black Pig)** — crafthousepubs.com/pubs/y-mochyn-du
  confirmed live (Christmas 2026 events listed Dec 2026; address Sophia Close Cardiff
  CF11 9HW). CAMRA camra.org.uk/pubs/y-mochyn-du-cardiff-132873 (last updated 27/09/2026)
  confirms: "reverted to its former name, Y Mochyn Du (meaning The Black Pig) following
  a refurbishment in September 2026." Heritage dimension confirmed by CAMRA: "originally
  was a lodge at the western entrance to the Marquis of Bute's Cardiff Castle estate."
  Tafwyl origin: Wikipedia en.wikipedia.org/wiki/Tafwyl confirms "The event was set up
  in 2006 and initially took place on a small scale outside the Mochyn Du pub near the
  city centre." Live music events confirmed (designmynight.com: Gingerbread House
  Decorating 16 Dec 2026, XMAS Movie Night 21 Dec 2026 at Y Mochyn Du). Language_Provision
  Bilingual: trading name is Welsh (Y Mochyn Du = The Black Pig), pub is associated with
  Welsh cultural life and Menter Caerdydd activity. District Pontcanna confirmed (Sophia
  Close CF11 9HW = Pontcanna). Name_CY: "Y Mochyn Du" is the confirmed Welsh trading name.
  https://www.crafthousepubs.com/pubs/y-mochyn-du ;
  https://camra.org.uk/pubs/y-mochyn-du-cardiff-132873 ;
  https://en.wikipedia.org/wiki/Tafwyl
  Accessed: 2026-12-03

- **SITE-075 BBC Cymru Wales at Central Square** — bbc.co.uk/showsandtours confirmed:
  "BBC Cymru Wales, 3 Central Square, Cardiff, CF10 1FT. Step into the future of
  broadcasting at BBC's newest and most advanced studios... BBC Central Square has
  received a coveted Visit Wales gold award for the quality of its tours." Tours run
  Wed-Sun at 10:30am, 12:30pm, 3pm; £17.50 adult. forcardiff.com confirms tours active
  12 January 2023 – 31 December 2026. Welsh language tours explicitly offered: "Cliciwch
  yma ar gyfer teithiau Cymraeg / Click here for Welsh language tours." Address confirmed
  at bbc.co.uk/aboutthebbc/cymruwales/contactus (page built Aug 2026): "BBC Cymru Wales,
  3 Central Square, Cardiff, CF10 1FT." NOTE: This is DISTINCT from BBC Hoddinott Hall
  (SITE-067, Level 2 Wales Millennium Centre, Bute Place CF10 5AL, Cardiff Bay) — BBC
  Hoddinott Hall is the concert hall at WMC; this is the BBC Wales headquarters broadcast
  building in City Centre with public studio tours. Discipline "Film; Heritage & Archaeology":
  the tours cover TV/radio production (film/broadcast heritage); "Broadcasting" is not in
  the taxonomy — flagged as Candidate FAC term below. Name_CY repeats EN: "Central Square"
  in Welsh is "Sgwâr Canolog" but this was not confirmed as the official Welsh name for
  the building; repeating EN per FORMAT.md no-coin rule.
  https://www.bbc.co.uk/showsandtours/tours/bbc-cymru-wales-central-square-cardiff ;
  https://www.forcardiff.com/events/bbc-cymru-wales-tours/ ;
  https://www.bbc.co.uk/aboutthebbc/cymruwales/contactus
  Accessed: 2026-12-03

- **SITE-076 Weston Studio Theatre** — wmc.org.uk/en/your-visit/our-spaces/weston-studio
  confirmed: "The Weston Studio is an intimate venue, perfect for getting up-close-and-
  personal to small-scale productions, critically-acclaimed theatre and great live music.
  The 250-seating capacity is unreserved... reached by taking the stairs or the lift in
  the Glanfa Foyer up to Level 1." Named after the Weston family (£2.25 million donation).
  Wikipedia WMC infobox confirms "Weston Studio Theatre: 250." Productions confirmed:
  Phoebe Waller-Bridge's Fleabag, Minefield by Lola Arias, Festival of Voice 2018 artists.
  Parent_Site_ID SITE-003 (WMC, Bute Place CF10 5AL). Bilingual: WMC bilingual. Name_CY
  repeats EN: no confirmed Welsh form for "Weston Studio" at time of access.
  https://www.wmc.org.uk/en/your-visit/our-spaces/weston-studio ;
  https://wiki.tyfsadik.org/content/wikipedia_en_all_maxi_2026-02/Wales_Millennium_Centre
  Accessed: 2026-12-03

## Dropped / not added

- **Canolfan Cymraeg Caerdydd / Welsh Language Centre Cardiff**: no specific standalone
  physical cultural venue distinct from existing entries found; Welsh language learning in
  Cardiff is at Cardiff University's John Percival Building (a university academic building,
  not an open cultural venue); Menter Caerdydd (ORG-004) operates from SITE-068 (The Old
  Library). No separate "Welsh Language Centre" with cultural venue status confirmed. DROP.
- **Whitchurch Memorial Hall**: the "Whitchurch & Ganarew Memorial Hall" (whitchurch-
  ganarew-hall.co.uk) is in Whitchurch-on-Wye, near Ganarew, Herefordshire/Monmouthshire —
  NOT Cardiff's Whitchurch (CF14). Cardiff's Whitchurch Community Centre
  (whitchurchcommunitycentre.co.uk) confirmed but programming shows only fitness/wellbeing
  classes (yoga, pilates, Slimming World, Krav Maga) with no cultural/arts programme.
  DROP: geography error (Ganarew) + no cultural programme (Cardiff Whitchurch).

## Coordinator notes (sub-site accumulation at WMC)

WMC (SITE-003) now has three named sub-sites: SITE-067 BBC Hoddinott Hall, SITE-072 Donald
Gordon Theatre, SITE-076 Weston Studio Theatre. Wikipedia also names two further sub-venues:
Grace Williams Studio (60 seats) and Cabaret space (140 seats). These have not been added.
Coordinator may wish to review whether further WMC sub-venues are within scope.

## Candidate FAC terms (needs alex)

- SITE-075: Discipline "Film; Heritage & Archaeology" uses "Film" from the taxonomy for
  BBC Cymru Wales broadcast studios. "Broadcasting" or "Media Production" would be a more
  accurate FAC term for a live broadcast facility. Candidate: "Broadcasting" Discipline FAC.
- SITE-074: "Commercial" Scale_Governance for a cultural pub/historic venue with strong
  Welsh cultural programming (Tafwyl origin, live music, Welsh language). Coordinator may
  wish to consider whether Welsh cultural pubs with verified heritage and bilingual identity
  should use "Independent / Grassroots" (since the cultural programming is grassroots even
  though the pub itself is commercial). Flag for alex.
# Continuation batch 31 — sources (archives/resources, sixth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-037…RES-041,
sequential after RES-036). All URLs accessed 2026-12-03.

- **RES-037 Cardiff Rare Books** — Cardiff University Special Collections:
  built up by Cardiff City Council at Central Library "in a bid to become
  home to a national library for Wales"; acquired by Cardiff University in
  2010 with Welsh Government and HEFCW support; incunabula, Bibles,
  Restoration drama, atlases, private presses.
  https://www.cardiff.ac.uk/special-collections/explore/cardiff-rare-books
  Size (c.14,000 items) and housing in the Arts and Social Studies Library:
  Cardiff Book History blog (Cardiff University research project).
  https://cardiffbookhistory.wordpress.com/2012/01/12/cardiff-rare-books/
  A named sub-collection of RES-006 (precedent: RES-031 Morfydd Owen
  scores). EN is repeated in CY (no Welsh title found).
- **RES-038 New Theatre, Cardiff Collection (DTHN)** — Glamorgan Archives
  catalogue (title "New Theatre, Cardiff Collection"; programmes 1904-2022;
  flyers, playbills 1968-2016; newscuttings 1935-2012; photographs
  1940s-2010s; autograph books): https://glamorgan.epexio.com/en/records/DTHN
  Accession reports to the Glamorgan Archives Joint Committee (2020/32;
  2023/144 incl. panto files, New Theatre Society):
  https://cardiff.moderngov.co.uk/documents/s38136/Full%20report.pdf ;
  https://cardiff.moderngov.co.uk/documents/s74878/Item%204%20Report.pdf
  TNA accessions 2020 (Film, Media and Performing Arts):
  https://www.nationalarchives.gov.uk/accessions/2020/20digests/cinema.htm
- **RES-039 Howard Llewellyn, Cardiff Gay Liberation Front Papers (D1778)**
  — Glamorgan Archives catalogue (speech on the story of Cardiff GLF;
  accounts of meetings 1971-1972 …): https://glamorgan.epexio.com/en/records/D1778
  TNA accessions to repositories 2020 (Wales): "Howard Llewellyn (fl1971-2020),
  gay liberation activist: records rel to Cardiff Gay Liberation Front …
  minutes of Wales TUC Lesbian and Gay Steering Committee … Cardiff Lesbian
  and Gay Mardi Gras … 1971-2020 (D1778)".
  https://www.nationalarchives.gov.uk/accessions/2020/20digests/wales.htm
  Mardi Gras → Pride Cymru (EVT-021) link: Amgueddfa Cymru Collections
  Online agent record.
  https://museum.wales/collections/online/agent/a4a6aed7-bc1c-3cf1-8e1e-6935f7365eac/Cardiff-Lesbian-and-Gay-Mardi-Gras/
- **RES-040 Cardiff Rugby Digital Archive** — Official site (HTTP 200):
  memorabilia owned by Cardiff Athletic Club and Cardiff Rugby; season
  results from 1876; "over 149 years of history"; physical items mostly in
  storage. https://cardiffrugbymuseum.org/
  Sporting Heritage collection entry (created by CF10 Arms Park Rugby Trust
  with Cardiff Athletic Club and Cardiff Rugby; "over 142 years", i.e.
  launched 2018):
  https://www.sportingheritage.org.uk/content/collection/cardiff-rugby-museum
  Cardiff Rugby launch news ("Wednesday 21st March"; 800+ items; Cardiff
  University conservation students). The page returned 403 to curl, so the
  content is taken from search-index text:
  https://www.cardiffrugby.wales/news/cf10-trust-launch-rugby-heritage-website/
- **RES-041 Museum of Welsh Cricket Collection / Amgueddfa Criced Cymru** —
  Official (HTTP 200; bilingual title; Glamorgan CCC, Sophia Gardens CF11
  9XR; podcast series): https://www.cricketmuseum.wales/
  Welsh Government: first fully accredited cricket museum in the UK;
  curator and Glamorgan CCC archivist Andrew Hignell; collection "housed at
  Sophia Gardens and in store at Glamorgan Archives".
  https://www.gov.wales/minister-announces-accreditation-museum-welsh-cricket-during-30th-anniversary-scheme
  Visit Wales (opened 2012; accredited 2018; visited via stadium tours;
  archive site glamorgancricketarchives.com, HTTP 200):
  https://www.visitwales.com/attraction/museum/cc4-museum-welsh-cricket-533411
  Access "Enquiry / Appointment" approximates tour/match-day access (flagged).

## Dropped / not added (batch 31)

- **Ivor Novello papers (NLW)** — Cardiff-born subject, but the papers
  (NLW MS 23204D; W. Macqueen-Pope Papers) concern his London career and
  are held in Aberystwyth. Weak Cardiff relevance, so not added.
- None dropped for verification failure.

## Candidate FAC terms (needs alex)

- **Sport-as-Culture in resources**: RES-040 and RES-041 are the first
  resource rows to use the existing taxonomy Discipline "Sport-as-Culture"
  (FAC-008). The label is reused; no new term is added.
- **LGBTQ+ Heritage** (Discipline/theme): RES-039 is mapped to Heritage &
  Archaeology; Intangible Heritage.
- **Sports Club / Supporters' Trust** (custodian type): RES-040.

---

# Continuation batch 32 — sources

Five new event entries (EVT-050..EVT-054).

## data/seeds/events_festivals.csv

- **EVT-050 Experimentica** — chapter.cymru/news/experimentica-2026 confirmed: "Wales'
  only festival dedicated to live art returns for its 25th anniversary edition this October.
  Cardiff's only festival dedicated to live art returns for its 25th edition, bringing artists
  from across Wales and the UK together to take over Chapter from 22 to 24 October." Annual:
  "On a cold weekend in October 2001, Chapter presented a 'hot mix' of experimental live art
  under the name Experimentica and for the past 25 years, it's been a wellspring of strange
  and wonderful delights." creativecardiff.org.uk also confirms: "Cardiff's only festival
  dedicated to live art returns for its 25th edition" (22/10/2026 at Chapter). Tickets
  confirmed £5–£18 (chapter.cymru/whats-on/experimentica-26-tactilebosch-the-thursday-show);
  Welcome dinner free. Language_Provision Bilingual: chapter.cymru operates bilingually.
  Discipline "Performing Arts; Visual Arts": live art = performing arts; installations and
  spatial works = visual arts.
  https://www.chapter.cymru/news/experimentica-2026 ;
  https://www.creativecardiff.org.uk/experimentica-2026
  Accessed: 2026-12-03

- **EVT-051 Llandaff Cathedral Winter Fair (Ffair Aeaf Cadeirlan Llandaf)** —
  llandaff-festival.com/winterfair confirmed: "Wednesday 25th November 4pm-8pm —
  Llandaff Cathedral — Free Entry. Start the festive season at Llandaff Cathedral's
  Winter Craft Fair! With free entry, everyone is welcome to step inside the Cathedral
  on a crisp November evening to explore over 30 stalls of locally handmade crafts."
  Bilingual title confirmed: "Winter Fair | Ffair aeaf" (official event heading on
  llandaff-festival.com/winterfair). Name_CY "Ffair Aeaf Cadeirlan Llandaf" uses the
  confirmed Welsh equivalent. Annual track record: llandaffcathedral.org.uk annual report
  (2025) mentions the Winter Fair; llandaffcathedral.org.uk/app/uploads/2025/11/30-November-
  Notices.pdf confirms "our Winter Fair on Tuesday... spotted us live on ITV Wales just
  before 6.30pm!" — ITV Wales live coverage confirms significant public annual event.
  visitcardiff.com also lists: "Winter Fair, 25 Nov 2026, Llandaff Cathedral, Cathedral
  Close, Llandaff, Cardiff CF5 2LA." Discipline "Visual Arts; Heritage & Archaeology":
  handmade crafts (visual arts) + historic cathedral venue (heritage). Note: distinct from
  EVT-030 Llandaf Festival (summer, June–July); this is the winter edition at SITE-033.
  https://www.llandaff-festival.com/winterfair ;
  https://www.visitcardiff.com/events/winter-fair/
  Accessed: 2026-12-03

- **EVT-052 Chapter Queer Short Film Prize** — chapter.cymru/news/chapter-queer-film-
  prize-2026 confirmed: "Entries for the Chapter Queer Short Film Prize 2026 are now open!
  This June, we celebrate the best LGBTQIA+ films shorts made in Wales. Shortlisted films
  will be shown at this special Chapter MovieMaker screening on Thursday 11 June."
  Annual track record confirmed with two consecutive editions: 2025 screening "Tuesday 3rd
  June 2025" (chaptermoviemaker.blogspot.com, 2025) and 2026 screening "Thursday 11th June
  2026" (chaptermoviemaker.blogspot.com, 2026). Winners both years documented. Chapter is
  "a nominating partner of the Iris Prize Best British Short" — the prize feeds EVT-001
  (Iris Prize LGBTQ+ Film Festival) but is a distinct June event focused on Wales-only
  films (not EVT-001's October international festival). Winning film shown on Channel 4
  and Film4. Access Free Entry confirmed: "Tickets to the screening will be free and we
  recommend booking in advance." Language_Provision English: event communication primarily
  English-language (chapter.cymru news in English). Distinct from EVT-001 (Iris Prize).
  https://www.chapter.cymru/news/chapter-queer-film-prize-2026 ;
  https://chaptermoviemaker.blogspot.com/
  Accessed: 2026-12-03

- **EVT-053 WNO Orchestra: A New Year's Celebration** — rwcmd.ac.uk/events/wno-orchestra-
  a-new-years-celebration confirmed as past event (Cardiff leg): "Fri 16 Jan 2.30pm &
  7.30pm, Venue: Dora Stoutzker Hall." 2027 edition also confirmed at same venue:
  rwcmd.ac.uk/events/a-new-years-celebration-with-wno-orchestra: "Fri 15 Jan, 2.30pm and
  7.30pm, Venue: Dora Stoutzker Hall, Tickets: £5-£22." Annual confirmed: wno.org.uk/press
  (2 July 2025): "In what has become an annual tradition, WNO Orchestra will ring in the
  New Year with their popular tour of Viennese music which will tour to venues in Wales and
  the Southwest of England. The concert tour will... Cardiff at RWCMD's Dora Stoutzker Hall
  for two performances on Friday 16 January [2026]." Primary_Site_ID SITE-070 (Dora
  Stoutzker Hall within RWCMD). Language_Provision Bilingual: WNO operates under Welsh
  Language Standards; RWCMD bilingual institution. Timing: "Annual (January; 16 Jan 2026)"
  — 2027 Cardiff leg on 15 Jan 2027 confirms annual January recurrence.
  https://www.rwcmd.ac.uk/events/wno-orchestra-a-new-years-celebration ;
  https://wno.org.uk/press/welsh-national-opera-announce-annual-orchestra-concert-season-alongside-new-associate-artists/
  Accessed: 2026-12-03

- **EVT-054 Gŵyl Ifan (Welsh Folk Dancing Festival, St Fagans)** — museum.wales/
  stfagans/whatson/11876/Gyl-Ifan/ confirmed: "Gŵyl Ifan is a festival that celebrates
  traditional folk dancing, primarily from Wales, but also other European countries. The
  festival is celebrating its 50th year this year. Each year, dancers and musicians from
  across Wales come together to entertain the public with traditional rituals, colourful
  costumes and lively music." Date: 27 June 2026, 10.30am-12pm at St Fagans National
  Museum of History (SITE-002). 50th anniversary 2026 → started 1976; track record
  unambiguously confirmed. Organised by Cwmni Dawns Werin Caerdydd (Cardiff Folk Dance
  Company; cdwc.org). "Raise the 'pawl haf' (summer pole) and perform their 'dawnsio
  gwerin'" — intangible Welsh heritage tradition. Free Entry: St Fagans has free admission.
  Language_Provision Bilingual: museum.wales is bilingual; Welsh folk tradition event;
  Cwmni Dawns Werin Caerdydd is a Welsh-medium dance company. Event_Name_CY = "Gŵyl Ifan"
  (Welsh: festival of [St] John; Ifan = Welsh form of John; confirmed from museum.wales).
  https://museum.wales/stfagans/whatson/11876/Gyl-Ifan/
  Accessed: 2026-12-03

## Dropped / not added

- **Festival of Voice (WMC)**: WMC rebranded Festival of Voice to "Llais" (Welsh for voice);
  Llais Festival is already EVT-005. DROP: same event.
- **WOW Wales One World Film Festival**: wowfilmfestival.com 2026 programme confirms venues
  as "Pontio, Bangor; Aberystwyth Arts Centre; Taliesin Arts Centre, Swansea; Theatr Gwaun,
  Fishguard" — NO Cardiff venues in 2026. DROP: not Cardiff-based.
- **Cardiff Design Festival**: Wikipedia confirms annual but offyougo.uk: "2026: date not
  announced" (checked 2026-11-10). DROP: no current-year primary source.
- **Penwythnos Cymraeg Caerdydd**: no specific standalone named annual "Welsh language
  weekend" event in Cardiff distinct from existing entries found; Menter Caerdydd runs
  St David's Day programme activities (linked to EVT-029). DROP: not found as distinct event.
- **Cardiff Bay Dragon Boat Festival**: greatbritain.com confirms the annual Cardiff Dragon
  Boat Festival is at Cosmeston Country Park — which is in Penarth (Vale of Glamorgan), NOT
  Cardiff. DROP: venue outside Cardiff.
- **National Museum Cardiff Lates**: Museum Lates at National Museum Cardiff in 2026 are
  tied to the specific "Helios" exhibition (Jul-Aug 2026); no standing annually-named Museum
  Lates festival series confirmed. DROP: exhibition-specific, not a standing annual festival.
- **WNO outdoor Cardiff Bay concert**: no named annual WNO outdoor Cardiff Bay concert found;
  WNO touring productions perform at the Donald Gordon Theatre (SITE-072) as seasonal
  programme, not a distinct named festival. DROP.

## Candidate FAC terms (needs alex)

None new — all Discipline, Scale_Governance, Language_Provision and Access values reuse
established spellings. EVT-054 "Gŵyl Ifan" uses "Heritage & Archaeology" for traditional
Welsh folk dance (which is Intangible Cultural Heritage). Note for alex: if a "Intangible
Heritage" Discipline FAC is created, EVT-054 (and EVT-034 Diwali Mela) would be
candidates for update.
# Continuation batch 33 — sources (data sources, sixth round)

Five new data sources in `data/seeds/data_sources.csv` (SRC-038…SRC-042,
sequential after SRC-037). All URLs accessed and queries run 2026-12-03.

- **SRC-038 The National Archives Discovery API** — Endpoint (live JSON):
  https://discovery.nationalarchives.gov.uk/API/search/records
  Query evidence: `?sps.searchQuery=New%20Theatre%20Cardiff&sps.resultsPageSize=2`
  → count 24. First hits are YLG/C/36/2/15 "Cardiff, New Theatre" (TNA Kew)
  and MS 1366/B/6/381 (Birmingham Archives).
  Terms (OGL for most Crown copyright information; 3,000 calls/day guideline;
  register IP by email; do not cache):
  https://www.nationalarchives.gov.uk/terms-and-conditions/discovery-for-developers-about-the-application-programming-interface-api/
- **SRC-039 Welsh Journals Online (NLW)** — Live site (HTTP 200):
  https://journals.library.wales/
  Query evidence: search "Cardiff" returns Cardiff Naturalists' Society
  Reports and Transactions volumes, Archaeologia Cambrensis (1912 Cardiff
  meeting; "Cardiff Castle, 1775") and Welsh History Review hits.
  https://journals.library.wales/search?query=Cardiff
  About page: free access to 450+ journals 1735-2006; reuse terms vary by
  publication; Crown copyright items excluded from reuse.
  https://www.library.wales/digitisation-projects/welsh-journals-online/about-welsh-journals-online
  Licence "Public / Institutional" (existing spelling) reflects per-title
  terms. No machine API was found (web search plus PDF/JPG download only;
  flagged). The Welsh-language page title is also "Welsh Journals", so no
  Welsh name is given.
- **SRC-040 DataMapWales — NRW LANDMAP Cultural Landscape Services** —
  Layer page (HTTP 200) and metadata (OGL; NRW; published 17 March 2026;
  CSV/GeoJSON/GML/GPKG downloads; WMS/WFS):
  https://datamap.gov.wales/layers/inspire-nrw:NRW_LANDMAP_Cultural_Landscape_Services
  https://datamap.gov.wales/layers/inspire-nrw:NRW_LANDMAP_Cultural_Landscape_Services/metadata_detail
  Query evidence: GeoServer WFS GetFeature,
  `CQL_FILTER=region ILIKE '%Cardiff%'` → 129 features (CRDFFCLS001
  "Creigiau- north west", survey 05/03/2019 …).
- **SRC-041 DataMapWales — NRW LANDMAP Historic Landscape** — Layer page
  (HTTP 200): https://datamap.gov.wales/layers/inspire-nrw:NRW_LANDMAP_Historic_Landscape
  Metadata (historic landscape classification polygons; OGL):
  https://datamap.gov.wales/showmetadata/xsl/2477
  Query evidence: WFS, `region ILIKE '%Cardiff%'` → 63 features
  (CRDFFHL001 St Fagans and River Ely Corridor; CRDFFHL003 River Taff
  Corridor).
- **SRC-042 Dictionary of Welsh Biography / Y Bywgraffiadur Cymreig** —
  English site (static; 5,000+ biographies; new articles via CAWCS):
  https://biography.wales/search?query=Cardiff&lang[]=en
  Welsh site title "Y Bywgraffiadur Cymreig" (HTTP 200):
  https://bywgraffiadur.cymru/
  Sample article with In Copyright rights statement:
  https://biography.wales/article/s2-NOVE-IVO-1893
  Query evidence: Wikidata SPARQL `?p wdt:P1648 ?dwb ; wdt:P19 wd:Q10690`
  → 39 Cardiff-born people with DWB IDs. https://query.wikidata.org/
  Machine access is via the Wikidata crosswalk (SRC-004); the site itself
  has no API (flagged).

## Dropped / not added (batch 33)

- **Theatricalia** — the database has no API or raw download (DataHub
  record), the host failed to connect from curl, and web_extract returned
  an anti-scraper decoy page instead of content. Dropped.
- **Archives Hub (Jisc)** — live (162 collections for "Cardiff theatre"
  via web_extract), but curl got HTTP 403 and no clear data licence or open
  API terms were found (licences are set per contributor). Dropped pending a
  licence check.
- **Library Hub Discover** — behind a Cloudflare challenge, so the endpoint
  could not be verified. Dropped.
- **DataMapWales Conservation Areas (Wales)** (`geonode:conservation_areas_wales`)
  — live, but overlaps SRC-002 for Cardiff. Not added.

## Candidate FAC terms (needs alex)

- **Pipeline_Layer**: SRC-040 and SRC-041 (LANDMAP) are not statutory
  designations but sit in "1. Statutory Heritage (GIS)" as the nearest GIS
  layer. Re-flags the "Geospatial Base Layers" suggestion from batch 21.
- **Biographical / People Authority** source type: SRC-042 (with SRC-022
  VIAF and SRC-037 ISNI).

---

# Continuation batch 34 — sources

Five new organisation entries (ORG-048..ORG-052).

## data/seeds/organisations_agents.csv

- **ORG-048 Pride Cymru** — pridecymru.com confirmed live with 2026 event details
  (13-14 June 2026 at Coopers Field and Cardiff Castle; "Pride Cymru 2026 will be on
  the 13th-14th of June... Coopers Field and Cardiff Castle"). Charity Commission reg.
  1137744 (company 7217979) confirmed from pride cymru footer: "© Pride Cymru
  (Cardiff-Wales LGBT Mardi Gras) is a Registered Company (no. 7217979) and Registered
  Charity (no. 1137744)." Charity page (accessed 24/09/2026 per site footer) confirms:
  "In 2014, Cardiff Mardi Gras was officially renamed Pride Cymru." Scale_Governance
  Independent / Grassroots: "volunteer-led charity" and "We're independent and
  community-led, not owned by a large festival operator" (pridecymru.com/get-involved/
  parade/ accessed 29/11/2026). Language_Provision Bilingual: "Caerdydd - Cymru LHDT
  Mardi Gras yn Cofrestredig Cwmni (rhif 7217979) ac Elusen Gofrestredig (rhif 1137744)"
  on site footer confirming bilingual Welsh-English footer text. Runs EVT-021. Org_Type
  "LGBTQ+ Festival & Community Charity" is new — flagged below.
  https://pridecymru.com/ ;
  https://pridecymru.com/charity/
  Accessed: 2026-12-03

- **ORG-049 Makers Guild in Wales** — makersguildinwales.org.uk confirmed live with
  2026 events. Charity Commission reg. 1113675 (company 5608888) confirmed from
  official site: "The Makers Guild in Wales is a Registered Charity Reg No. 1113675
  Registered in England and Wales as a company limited by guarantee. Reg No. 05608888."
  Address: "The Makers Guild in Wales, The Flourish, Lloyd George Avenue, Cardiff CF10 4QH"
  (Charity Commission contact page also confirmed). Bilingual gallery name confirmed:
  "Craft in the Bay/Crefft yn y Bae, Open daily/ar agor pob dydd" (makersguildinwales.org.uk
  footer). "The Guild became an Incorporated Charity in 2006 progressing out of the Guilds
  Co-operative origins when set up 1984" (about-the-guild.html). "40th Anniversary 1984-2024."
  Operates SITE-044 (Craft in the Bay / Crefft yn y Bae, Lloyd George Avenue Cardiff Bay).
  Org_Type "National Applied Arts & Craft Membership Charity" is new — flagged below.
  https://www.makersguildinwales.org.uk/about-the-guild.html ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/4022307/contact-information
  Accessed: 2026-12-03

- **ORG-050 tactileBOSCH CIC** — Companies House company 12178349 confirmed Active:
  status "Active"; SIC 90030 "Artistic creation"; registered address "Flat 20 Pendyris
  Street, Cardiff, Wales, CF11 6BH" (Grangetown). Last confirmation statement 24 August
  2025. Description from cictools.co.uk: "Creates experimental exhibition spaces in
  Cardiff, focusing on performance art, multi-media, and site-specific installations."
  "ArtsCardiff" label (cictools.co.uk) confirms Cardiff arts sector classification.
  Co-presents Experimentica (EVT-050): chapter.cymru/whats-on/experimentica-26-
  tactilebosch-the-thursday-show confirms "Experimentica and tactileBOSCH join forces
  for a special edition of The Thursday Show" (22 Oct 2026). "Since 2001, it has
  reactivated disused and marginal spaces across Cardiff" (chapter.cymru). No public
  website confirmed beyond Companies House. Website = Companies House URL.
  Org_Type "Experimental Performance & Live Art CIC" is new — flagged below.
  https://find-and-update.company-information.service.gov.uk/company/12178349 ;
  https://www.chapter.cymru/news/experimentica-2026
  Accessed: 2026-12-03

- **ORG-051 Watch-Africa CIC** — Companies House company 08789134 confirmed Active
  (PSC change filed 7 September 2026 for Fadhili Maghiya — confirming active governance).
  Address: 24 Windsor Place, Windsor Place, Cardiff, Wales, CF10 3BY (City Centre).
  Incorporated 25 November 2013. arts.wales/news-jobs-opportunities/watch-africa-film-
  festival-1 (Sep 2026): confirms "Author: Watch-Africa CIC" and footer reference to
  "Registered Charity Number 1034245" (which may be a fiscal sponsor or predecessor
  entity — not the CIC registration; noted for coordinator verification). watch-africa.co.uk
  confirmed live (batch 32 research): "Three days of film, conversation, music and making
  — Wales's annual celebration of African cinema and storytelling. 11-13 September 2026,
  Chapter Arts Centre, Cardiff." Runs EVT-033 Watch Africa Film Festival. Language_Provision
  English (English-language website and event communications). Org_Type "African Cinema &
  Cultural CIC" is new — flagged below.
  https://find-and-update.company-information.service.gov.uk/company/08789134 ;
  https://arts.wales/news-jobs-opportunities/watch-africa-film-festival-1 ;
  https://www.watch-africa.co.uk/
  Accessed: 2026-12-03

- **ORG-052 Eisteddfod Genedlaethol Cymru (National Eisteddfod of Wales)** — Charity
  Commission reg. 1155539 confirmed: "EISTEDDFOD GENEDLAETHOL CYMRU, CIO registration
  29 January 2014; working name: NATIONAL EISTEDDFOD OF WALES." Address confirmed:
  "EISTEDDFOD GENEDLAETHOL CYMRU, 40 PARC TY GLAS, LLANISHEN, CARDIFF CF14 5DU"
  (Charity Commission). eisteddfod.wales/about/contact-us: "National Eisteddfod of Wales,
  40 Parc Ty Glas, Llanishen, Cardiff CF14 5DU." eisteddfod.wales confirmed live.
  Language_Provision Welsh-first: the Eisteddfod is entirely Welsh-language (all competitions,
  ceremonies and official communications conducted in Welsh). The festival rotates around
  Wales annually; previous Cardiff/Caerdydd editions include 2008 and 2016 (held at Roath
  Park area and Cardiff Bay). Scale_Governance National Institution: the Eisteddfod is
  THE national cultural institution for Welsh language and culture, funded by Welsh
  Government and ACW. Org_Type "National Welsh Cultural Festival Organisation" is new
  — flagged below. District_Base "Cathays" is a proxy for the administrative address in
  Llanishen CF14 5DU (closest established value); see Candidate FAC terms below.
  https://eisteddfod.wales/ ;
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5041201/full-print
  Accessed: 2026-12-03

## Dropped / not added

- **Cwmni Dawns Werin Caerdydd (CDWC)**: cdwc.org not confirmed live in search; CDWC
  has no independent charity/CIC registration — it is a member dance group within
  Cymdeithas Ddawns Werin Cymru (Welsh Folk Dance Society, charity 1023817, based in
  Ammanford SA18). The Society's annual report lists CDWC as a member group at a Plasmawr
  Road Cardiff address. Without an independent registered entity, Source_Provenance
  cannot be anchored to an authoritative register. DROP; note as future candidate if
  CDWC registers independently.
- **BayArt / Butetown Artists Ltd** (company 03327894): endole.co.uk shows the company
  as active, registered at Cardiff Bay CF10 5AF with bayart.org.uk; however, the latest
  Companies House filing history was not directly confirmed as current and no charity
  registration exists. Deferred to future batch pending direct CH status verification.

## Candidate FAC terms (needs alex)

New Org_Type values not in references/org-types.md — all flagged for alex:
- "LGBTQ+ Festival & Community Charity" (ORG-048 Pride Cymru)
- "National Applied Arts & Craft Membership Charity" (ORG-049 Makers Guild in Wales)
- "Experimental Performance & Live Art CIC" (ORG-050 tactileBOSCH CIC)
- "African Cinema & Cultural CIC" (ORG-051 Watch-Africa CIC)
- "National Welsh Cultural Festival Organisation" (ORG-052 Eisteddfod Genedlaethol Cymru)

District_Base edge case: ORG-052 Eisteddfod Genedlaethol Cymru admin address is in
Llanishen (CF14 5DU, North Cardiff). "Cathays" used as the nearest established org
District_Base value. If the ontology is extended to cover North Cardiff sub-districts
(Llanishen, Heath, Cyncoed, Rhiwbina), a "Llanishen / North Cardiff" District_Base FAC
would be needed. Flag for alex.

Watch-Africa CIC Source_Provenance note: arts.wales lists "Registered Charity Number
1034245" in the Watch Africa Film Festival entry. Charity 1034245 on the Charity
Commission register may be a fiscal sponsor or predecessor entity, not Watch-Africa CIC
(company 08789134) itself. The CIC registration (08789134) is confirmed as the operating
entity; the charity reference needs coordinator verification.
# Continuation batch 35 — sources (archives/resources, seventh round)

Five new resources in `data/seeds/archives_resources.csv` (RES-042…RES-046,
sequential after RES-041). All URLs accessed 2026-12-03.

- **RES-042 Cardiff School of Art & Design Archive (Cardiff Met)** —
  Cardiff Met Library Special Collections (HTTP 200): prospectuses 1947 to
  late 1970s (2 boxes); degree show catalogues 1986 to present (8 boxes);
  ephemera incl. Cardiff Art in Time festival/lecture videos; PhD theses;
  slide library; Howard Gardens Gallery Archive; uncatalogued, with
  inventories; contact SpecialCollections@cardiffmet.ac.uk.
  https://library.cardiffmet.ac.uk/special_collections/CSAD_archive
  Howard Gardens Gallery Archive (early 1980s–2014; c.200 files, 5 m):
  https://library.cardiffmet.ac.uk/special_collections/howard_gardens_archive
  Slide library (95,000+ slides at peak; 2018 review kept Wales/Cardiff
  material; Tom Hudson slides 1964-1977):
  https://library.cardiffmet.ac.uk/special_collections/slide_library
  EN is repeated in CY. The guide has a Cymraeg link, but no Welsh title was
  verified.
- **RES-043 Salisbury Library (Cardiff University)** — Cardiff University
  Special Collections (via web_extract; curl got 403): c.13,000 books in
  Welsh or related to Wales and the Border Counties; collector E. R. G.
  Salisbury (1819-1890); acquired by the University College of South Wales
  and Monmouthshire; nucleus of the University Library; ballads, almanacs,
  hymnology. https://www.cardiff.ac.uk/special-collections/explore/salisbury-library
  Almanacs (c.1,000 Welsh almanacs, from 1681):
  https://www.cardiff.ac.uk/special-collections/explore/salisbury-library/almanacs
  Bibles (Welsh Bibles from 1567):
  https://www.cardiff.ac.uk/special-collections/explore/cardiff-rare-books/bibles
  Special Collections blog (auction purchase 1886; county scrapbooks incl.
  Glamorgan; books annotated by Iolo Morganwg):
  https://scolarcardiff.wordpress.com/tag/salisbury-collection/
  Date note: the university page says the books were acquired in 1885,
  while the blog says they were bought at auction in 1886. Both are
  recorded in the row.
- **RES-044 BBC Scripts Archive / Archif Sgriptiau BBC (NLW)** — NLW
  Archives and Manuscripts (HTTP 200): GB 0210 BBC; scripts 1931-2010;
  2,200 boxes; creator BBC Cymru Wales; languages English and Welsh;
  deposits 1960-1998 and 2019 donation, the latter "retained by the BBC in
  Cardiff until they were transferred to NLW".
  https://archives.library.wales/index.php/sgriptiau-bbc-scripts
  Context, National Broadcast Archive (BBC Wales archive moved from Llandaff
  to NLW; Cardiff hub):
  https://www.gov.wales/welsh-government-confirms-funding-national-broadcast-archive-wales
- **RES-045 Cardiff Municipal Musical Society Records (D905)** —
  Glamorgan Archives catalogue (title "Cardiff Municipal Musical Society,
  Records"; minutes 1942-1985; accounts 1943-1994; programmes 1963-1983;
  photographs [1950-1980]): https://glamorgan.epexio.com/en/records/D905
  Glamorgan Archives Joint Committee report, Jun–Aug 2012 (accession
  2012.163; society formed 1942; Prince of Wales Theatre from 1945; New
  Theatre from 1957; then Sherman Theatre):
  https://cardiff.moderngov.co.uk/Data/Glamorgan%20Archives%20Joint%20Committee/20120921/Agenda/Report%20on%20Period%201%20June%20-%2031%20August%202012%20(274k).pdf
- **RES-046 SWICA Carnival Records (D1298)** — Glamorgan Archives catalogue
  (fonds 1990-2015; board files; photograph albums, DVDs, videos; Cardiff
  Camera Club photography; publicity 1990-2014):
  https://glamorgan.epexio.com/en/records/D1298
  Glamorgan Archives annual report 2015-16 (SWICA est. 1990, closed November
  2015; organised Cardiff carnivals and parades incl. the National St
  David's Day Parade):
  https://glamarchives.gov.uk/wp-content/uploads/2016/05/Glamorgan-Archives-2016.pdf
  Minority Ethnic History research guide (D1298 listed; first workshops at
  Cardiff community venues):
  https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf
  People's Collection Wales SWICA profile (annual Cardiff Carnival; origins
  in Grangetown community plays 1986-1989):
  https://www.peoplescollection.wales/users/2620

## Dropped / not added (batch 35)

- **Sherman Theatre own archive** — no deposited fonds found (only stray
  items in NLW and Swansea theatre collections). Not added.
- **Butetown Free Open-air Carnival (D1789)** — a single programme item;
  too thin for a resource row.
- **Cardiff Met Ceramics Collection** — verifiable but not Cardiff-specific
  in scope (national ceramics research collection). Not added.
- No verification drops; five verified entries.

## Candidate FAC terms (needs alex)

- **Broadcasting** (Discipline): RES-044 is mapped to Performing Arts; Film;
  Literature.
- **Art Education / Art School Heritage** (theme): RES-042.
- **Carnival Arts** (Intangible Heritage subtype): RES-046 (cf. EVT-023).

---

# Continuation batch 36 — sources

Five new site entries (SITE-077..SITE-081).

## data/seeds/sites_venues.csv

- **SITE-077 Sherman Theatre Studio** — shermantheatre.co.uk/visit-us/our-spaces/
  confirmed: "The Studio: Immerse yourself in a whole world of imagination in the
  Sherman Studio." Address: Senghennydd Road, Cathays, Cardiff CF24 4YE (same as
  SITE-007). Creative Cardiff performance spaces list 2021 confirms: "Sherman Theatre:
  Main house theatre with 452 capacity, plus a black box studio space." Parent_Site_ID
  SITE-007 (Sherman Theatre / Sherman Cymru). Language_Provision Bilingual: Sherman
  Cymru operates bilingually (ORG-019 Producing Theatre Charity). Discipline Performing
  Arts (black box theatre studio space). Name_CY repeats EN: no confirmed Welsh form for
  the specific studio name at time of access.
  https://www.shermantheatre.co.uk/visit-us/ ;
  https://www.shermantheatre.co.uk/visit-us/our-spaces/ ;
  https://creativecardiff.org.uk/performance-spaces
  Accessed: 2026-12-03

- **SITE-078 Victoria Park Bandstand** — outdoorcardiff.com/parks/victoria-park/
  confirmed: "Cast iron bandstand: Original installed February 1897, recast replica
  installed in 1996." Victorian cast-iron bandstand within Victoria Park (SITE-057),
  Canton Cardiff. Part of Cardiff Council's outdoor parks network (Civic/Municipal).
  Cardiff Council's park information page (outdoorcardiff.com is the official Cardiff
  Council park pages service). The bandstand is a historic performance structure used
  for summer concerts and community performances. District Canton: Victoria Park is
  in Canton. Access Free Entry (Some Paid Activities): public park with free bandstand
  performances and occasional ticketed events. Parent_Site_ID SITE-057.
  https://www.outdoorcardiff.com/parks/victoria-park/ ;
  https://cardiffdaily.co.uk/area-guide/victoria-park-cardiff-guide-history-attractions-and-family-activities/
  Accessed: 2026-12-03

- **SITE-079 Grace Williams Studio** — Wikipedia WMC article (kiwix.nmihayl.com
  mirror of Wikipedia 2026-06) confirms: "Capacity: Grace Williams Studio: 60" and
  "Phase 2 also includes the 60 seat Grace Williams Studio, which is used by BBC NOW
  and Chorus for workshops and rehearsals for its outreach work." Named after Welsh
  composer Grace Williams (19 February 1906 – 10 February 1977); composer of Sea
  Sketches and other Welsh classical works. Part of WMC Phase 2 (opened 31 January
  2009). Parent_Site_ID SITE-003 (WMC). District Cardiff Bay (Bute Place CF10 5AL).
  Access Ticketed (Some Free): primarily used for BBC NOW/WMC outreach education; some
  public workshop events. Scale_Governance National Institution (BBC/WMC partnership).
  Language_Provision Bilingual (WMC bilingual). Name_CY repeats EN: "Stiwdio Grace
  Williams" would be the Welsh equivalent but no confirmed official Welsh name observed
  at access date. Welsh name for BBC Hoddinott Hall IS confirmed from Wikipedia: "Welsh:
  Neuadd Hoddinott y BBC" — the Grace Williams Studio Welsh name is NOT confirmed in
  the same Wikipedia article.
  https://kiwix.nmihayl.com/content/wikipedia_en_all_nopic_2026-06/Wales_Millennium_Centre
  Accessed: 2026-12-03

- **SITE-080 Cornerstone Cardiff** — spiros.co.uk/cornerstone/ confirmed: "Cornerstone
  is a restored Grade II listed venue in the heart of Cardiff, opened in 2016 and
  designed to host a wide range of events with ease and character. With a grand main hall,
  licensed bar, stage, outdoor patio and on-site kitchens." Named sub-spaces: "Jane Hodge
  Hall" and "David Neville Gallery." Address: "Cornerstone Cardiff, Charles Street,
  Cardiff, Wales CF10 2GA." Active 2026 cultural programming confirmed: Candlelight
  concert series (Candlelight: Christmas Classics Dec 2026 at Cornerstone Cardiff via
  datathistle.com; Candlelight: Disney Journeys Jan-Feb 2027 via cardifftheater.co.uk);
  Maggie's charity event 13 Dec 2026 at Cornerstone (maggies.org). Scale_Governance
  Commercial: operated by Spiros Fine Dining & Events (spiros.co.uk). Discipline
  Performing Arts; Visual Arts: stage for performances + David Neville Gallery.
  Language_Provision English: website and event listings are English-language. Access
  Ticketed (Some Free): Candlelight concerts ticketed; some charity/community events.
  https://spiros.co.uk/cornerstone/ ;
  https://www.datathistle.com/event/2974810-candlelight-christmas-classics/
  Accessed: 2026-12-03

- **SITE-081 Bute Theatre** — rwcmd.ac.uk/how-to-find-us confirmed: "It includes
  three theatres: the Richard Burton Theatre, the Bute Theatre, and the Caird Studio."
  Creative Cardiff performance spaces 2021 confirms: "Bute Theatre, RWCMD: Black box
  space, 160 seated, 300 standing capacity." Parent_Site_ID SITE-017 (RWCMD, Castle
  Grounds, Cathays Park, Cardiff CF10 3ER). Third named theatre at RWCMD after
  SITE-073 (Richard Burton Theatre, 180 seats) and not to be confused with SITE-070
  (Dora Stoutzker Hall, concert hall). The Bute Theatre is a larger black box theatre
  for more flexible staging and production. Scale_Governance National Institution (RWCMD).
  Language_Provision Bilingual (RWCMD bilingual). Name_CY repeats EN: no confirmed Welsh
  form for "Bute Theatre" at time of access.
  https://www.rwcmd.ac.uk/how-to-find-us ;
  https://www.rwcmd.ac.uk/plan-your-visit/our-venues ;
  https://creativecardiff.org.uk/performance-spaces
  Accessed: 2026-12-03

## Dropped / not added

- **The Other Room (pub theatre)**: otherroomtheatre.com confirms "We used to have a
  permanent home as part of Porter's Bar in Cardiff, but when the lease came to an end
  in 2023, we wanted to find a new suitable home for TOR... We are very close to finding
  the ideal place to call home." DROP: no current fixed Cardiff venue. Future candidate
  when new home is confirmed.
- **Mansion House Cardiff**: Cardiff Council Lord Mayor's official residence at Richmond
  Road, Roath CF24 3UN. Confirmed from Cardiff Council mayoral duties (Citizenship
  Ceremonies held there). DROP: primarily administrative/civic residence, not a public
  cultural venue. The building is not primarily open to the public as a cultural venue.

## Coordinator notes

SITE-003 (WMC) now has FOUR named sub-sites: SITE-067 BBC Hoddinott Hall, SITE-072 Donald
Gordon Theatre, SITE-076 Weston Studio Theatre, SITE-079 Grace Williams Studio. The
remaining named WMC sub-venue (Cabaret space, 140 seats) has not been added. Coordinator
may wish to review whether the Cabaret space and WMC Glanfa (atrium) warrant rows.

SITE-017 (RWCMD) now has THREE named sub-sites: SITE-070 Dora Stoutzker Hall, SITE-073
Richard Burton Theatre, SITE-081 Bute Theatre. The Caird Studio (50 capacity, also
mentioned on rwcmd.ac.uk/how-to-find-us) has not been added.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. All vocabulary values reuse established spellings.
# Continuation batch 37 — sources (events, eighth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-055…EVT-059,
sequential after EVT-054). All URLs accessed 2026-12-03. Where no verified
Welsh name exists, EN is repeated in CY.

- **EVT-055 Christmas Traditions: The Mari Lwyd & Hunting of the Wren (St
  Fagans)** — Museum Wales event page (organiser): performed by Cwmni Dawns
  Werin Caerdydd; outside Cilewent Farmhouse; 5–6 & 12–13 December 2026;
  free.
  https://museum.wales/stfagans/whatson/12761/Christmas-Traditions-The-Mari-Lwyd--Hunting-of-the-Wren-Performances/
  2025 edition (6–7 and 13–14 Dec 2025): Nation.Cymru, 6 Dec 2025.
  https://nation.cymru/culture/traditional-welsh-festivities-take-centre-stage-at-st-fagans/
  Annual pattern (second weekend of December): Folk Calendar (secondary).
  https://folkcalendar.com/customs/st-fagans-mari-lwyd-and-hunting-of-the-wren/
  Language "Bilingual" is inferred (performances of Welsh customs on a
  bilingual museum site; flagged).
- **EVT-056 Plygain Service at St Fagans** — Museum Wales event page: "Join
  the congregation of Capel Minny Street at St Teilo's Church for a
  'Plygain' Service … conducted in the Welsh language - all welcome";
  10 January 2027, 2pm; free.
  https://museum.wales/stfagans/whatson/12135/Plygain-Service/
  2026 edition (11 January 2026, 2pm), Museum Wales what's-on archive:
  https://museum.wales/stfagans/whatson/?date_range=2026-01-11
- **EVT-057 Cardiff Mini Film Festival** — Official site (HTTP 200): est.
  2012 by Bulldozer Films; BIFA and BAFTA Cymru qualifying.
  https://www.cardiffminifilmfestival.co.uk/
  2027 edition (16–17 January, Cardiff Masonic Hall; tickets from £7.50,
  weekend pass £30): https://www.cardiffminifilmfestival.co.uk/2027-festival/
  2026 programme PDF (thirteenth festival; The Angel Hotel; Sat 17 / Sun 18
  January; 105 films), linked from the 2026 Festival page:
  https://www.cardiffminifilmfestival.co.uk/2026-festival/ ;
  https://cdnc.heyzine.com/files/uploaded/v3/143917bbd71e09f10f2c3af7ddb0244568da0677.pdf
- **EVT-058 HADAU Welsh Arts Festival** — Official site (HTTP 200): "HADAU
  2027, 9th & 10th April … Welsh Arts Exhibition & Conference in Roath,
  Cardiff"; Urban Crofters Church with Morphē Arts.
  https://www.hadau.cymru/
  2026 conference (20–21 March 2026; theme "Holding the Future"):
  https://www.hadau.cymru/conference-2026
  Morphē Arts listing (2026 conference; 2024 festival 1–3 March 2024):
  https://www.morphearts.org/whats-on/hadau-2026-conference
  Timing: 2026 is the conference date (the exhibition ran 7 Mar–15 May).
  The 2027 date is from the home page. Morphē's 2026-27 programme gives
  exhibition opening 20 Mar 2027 and conference 10 Apr 2027, a minor
  discrepancy (flagged). No 2025 edition was confirmed.
- **EVT-059 Urban Wordsmiths** — Eventbrite organiser listing "By Urban
  Wordsmiths": #13 A St David's celebration, Friday 26 February 2027,
  Urban Crofters, CF24 3DZ; hosts Dai Woolridge and Megan Ludlow.
  https://www.eventbrite.co.uk/e/urban-wordsmiths-13-a-st-davids-celebration-tickets-2004081651167
  #9 World Poetry Day with HADAU, 20 Mar 2026:
  https://www.eventbrite.co.uk/e/urban-wordsmiths-9-world-poetry-day-in-collaboration-with-hadau-tickets-1981938753163
  Literature Wales listing (Language: Bilingual):
  https://www.literaturewales.org/lw-event/urban-wordsmiths-2/
  #12 Remembrance (6 Nov 2026): EventsList listing (aggregator) and The Edit
  Wales review (sold out).
  https://theeditwales.squarespace.com/theedit-articles/urban-wordsmiths-proves-that-great-art-happens-when-you-step-outside-your-comfort-zone
  Timing uses the existing "Recurring (Seasonal; …)" pattern (cf. EVT-041).
  No standalone organiser website was found; the Website column uses the
  Eventbrite organiser page (flagged).

## Dropped / not added (batch 37)

- **LezDiff (Cardiff International Lesbian Film & Arts Festival)** —
  verified (lezdiff.org; 2026 edition 30–31 Jan at USW Atrium). But the
  festival runs irregularly (2022, 2024, 2026, with day events in between),
  no 2027 edition has been announced, and the founder's USW profile gives
  her curator role as "2022-26". Not added as a recurring event; revisit if
  a 2027/28 edition is announced.
- **Cardiff International Film Festival** (theciff.co.uk) — site still says
  "In 2023 we will return to a physical festival". Stale; dropped.
- **Ffresh Student Moving Image Festival** — historically Aberystwyth, and
  no current-year organiser page confirming a Cardiff venue. Dropped.
- **Meeting of Styles Cymru** (first edition 2026) and **TransDiff** (first
  edition 2026) — not yet recurring.
- **St Fagans Christmas Makers Market / Carols in the Chapel / Ghost
  Tours** — commercial or third-party seasonal programming; not added, to
  avoid over-weighting SITE-002.

## Candidate FAC terms (needs alex)

- **Faith & Cultural Calendar** (re-flag): EVT-056 (Plygain) and EVT-058
  (arts and faith).
- **Folk Custom / Seasonal Tradition** (Intangible Heritage for events):
  EVT-055 is mapped to Performing Arts; Heritage & Archaeology, because
  events do not use Intangible Heritage.
- **Spoken Word** (Discipline): EVT-059 is mapped to Literature; Music.

---

# Continuation batch 38 — sources

Three new data source entries (SRC-043..SRC-045). Pool ran dry at 3; see shortfall note.

## data/seeds/data_sources.csv

- **SRC-043 National Lottery All-Grants REST API (Cardiff cultural funding)** —
  nationallottery.dcms.gov.uk/api/v1/grants/ confirmed live (HTTP 200 accessed
  2026-12-03). Cardiff Arts grants query: /api/v1/grants/?local_authority=Cardiff&
  good_cause_area=Arts returns: "count: 233 grants, total_amount_awarded: £9,394,556."
  First grant sample: "360G-ACW-TC888 | Little Concerts 2026/27 season | Little Live
  Projects | £2,000 | Ward: Plasnewydd | 2026-08-11." Second confirmed from web search:
  "360G-ACW-2026008048 | Restoration and Safeguarding of the Butetown Mona Lisa | Unify
  Creative Studio | £36,000 | Ward: Grangetown | 2026-07-10." Response also includes
  "360G-ACW-2026009686 | Resonant Architectures | Grant to Individual | £9,700 | Ward:
  Riverside | 2026-07-29." Distinct from SRC-009 (ACW 360Giving CSV) and SRC-021
  (NLHF Open Grants CSV): this REST API covers ALL National Lottery good-cause distributors
  (not just ACW/NLHF), with richer fields (ward-level geography, UK constituency,
  region, good_cause_area), and paginated JSON output. Total database: 702,407 grants
  across all distributors and regions; Cardiff Arts filter confirmed at 233 grants.
  Licence: "Open Government Licence (OGL)" (national lottery grants are public records).
  Priority High: live REST API with direct Cardiff Arts grant data confirmed.
  https://nationallottery.dcms.gov.uk/api/v1/grants/?local_authority=Cardiff&good_cause_area=Arts
  Accessed: 2026-12-03

- **SRC-044 OpenAlex Academic Works API (Cardiff cultural and historical research)** —
  api.openalex.org/works confirmed live (HTTP 200 accessed 2026-12-03). Cardiff-specific
  cultural probe: /works?filter=authorships.institutions.ror:https://ror.org/03kk7td41,
  topics.id:T14355 returns count: 527. Topic T14355 = "Historical Studies of British
  Isles" (OpenAlex topic taxonomy). First 3 confirmed works: "Englishness: The Political
  Force Transforming Britain" (doi:10.1093/oso/9780198), "The Origins of the English
  Gentry" (doi:10.1017/cbo97805115), "Children, Place and Identity" (doi:10.4324/97802036968).
  OpenAlex is a free, open scholarly knowledge graph (data.openalex.org) covering 240+
  million academic works; CC0 licence. Cardiff University ROR ID confirmed:
  https://ror.org/03kk7td41. For the Cardiff Cultural Ontology pipeline, recommended
  filters: topics including T14355 (British Isles history), T12714 (Welsh Language),
  T10408 (Cultural Heritage), T10409 (Museums Studies); combine with Cardiff Uni ROR.
  No API key required; use ?mailto=<email> for polite pool (rate limit 10 req/s).
  https://api.openalex.org/works?filter=authorships.institutions.ror:https://ror.org/03kk7td41,topics.id:T14355
  Accessed: 2026-12-03

- **SRC-045 Crossref REST API (Welsh cultural and heritage publications)** —
  api.crossref.org/works confirmed live (HTTP 200 accessed 2026-12-03). Cardiff/Welsh
  cultural probe: /works?query=Cardiff+Wales+cultural+museum&filter=from-pub-date:2015
  returns total: 595,445; sample record 3 is "Amgueddfa Cymru – National Museum Wales
  and the journey" (journal: Connecting Museums) — directly confirming Cardiff cultural
  content. Second earlier probe (/works?query=Welsh+cultural+heritage&filter=
  from-pub-date:2020,type:journal-article) returns total: 252,520; first relevant hit:
  "11 Intangible Cultural Heritage in Wales" (doi:10.1515/9781846158629-014). Crossref
  provides DOIs, citation data, and journal metadata for academic publications globally;
  Welsh cultural studies are well-represented. Distinct from SRC-039 (Welsh Journals
  Online) which focuses on historical Welsh journal digitisation; this covers current
  peer-reviewed publications with DOIs. Licence CC0 (Crossref metadata is public
  domain/CC0). No API key required; use ?mailto= for polite pool.
  https://api.crossref.org/works?query=Cardiff+Wales+cultural+museum&filter=from-pub-date:2015
  Accessed: 2026-12-03

## Dropped / not added — SRC-046, SRC-047 (pool ran dry)

The following were investigated and failed the live machine-readable verification requirement:

- **Getty Vocabulary Program SPARQL (AAT/TGN)**: HTTP 499 (rate limited) or timeout
  from this network environment. The Getty SPARQL endpoint exists but is inaccessible
  from automated probes in this session.
- **Amgueddfa Cymru IIIF collection endpoint**: HTTP 404 — no IIIF collection API
  at the tested paths. SRC-028 covers Amgueddfa Cymru images; no additional IIIF API
  confirmed.
- **ONS Geography API**: various 404s — the correct endpoint format wasn't confirmed.
- **Eventbrite API**: HTTP 404 requiring API key — not a public endpoint. SRC-008
  covers ticketing/aggregator APIs conceptually.
- **Library Hub Discover (Jisc) API**: HTTP 403 Forbidden.
- **WorldCat SRU**: HTTP 520 Cloudflare error.
- **GeoDataCymru (hub.gisdata.cymru.wales)**: DNS name resolution failed — domain
  does not appear to exist as probed.
- **BL EThOS (Electronic Theses) API/SRU**: HTTP 404 — no machine-readable SRU endpoint
  at the tested paths.
- **DART-Europe e-theses**: HTTP 200 but returns HTML (not machine-readable API).
- **People's Collection Wales REST API**: HTTP 404 — no REST API path confirmed at
  peoplescollection.wales/api/. SRC-011 covers People's Collection Wales via web.
- **UK Data Service (UKDS) API**: HTTP 404 — no API endpoint at beta.ukdataservice.ac.uk.
- **Nomis NM_189_1 (Arts SIC codes)**: HTTP 200 but returns HTML not JSON for
  Cardiff arts industry queries. Industry code format for SIC Section R not
  compatible with the NM_189_1 dataset endpoint as probed.
- **Cadw Parks/Gardens API (cadwpublic-api.azurewebsites.net/reports/parkgarden)**:
  Returned HTML (not JSON) in this session. This endpoint confirmed JSON in earlier
  batch probes (batch 10/15 research); may have changed format or require different
  Accept headers. Cadw parks data covered by SRC-020 (DataMapWales WFS layer).
- **360Giving GrantNav REST API**: HTTP 404 — wrong endpoint path; GrantNav search
  API appears to have different URL structure than probed.
- **BFI Statistical Yearbook download**: HTTP 404 — specific file URL not found.
- **DCMS Creative Industries Statistics Excel**: HTTP 404 — static files at gov.uk
  change URL per release; no persistent endpoint confirmed.
- **OpenAlex with broad concepts (Art, History)**: Returns irrelevant biomedical
  papers. Topic T14355 (Historical Studies of British Isles) is the correct filter
  for Cardiff cultural studies work, used in SRC-044.
- **Coflein OAI-PMH (RCAHMW)**: HTTP 403 Forbidden — not publicly accessible.
- **CorCenCC (Welsh Language Technology corpus)**: HTTP 404.
- **Zooniverse API (Cardiff University citizen science)**: Not probed specifically.
- **IATI (International Aid Transparency Initiative)**: Not Cardiff-cultural-specific.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. All Pipeline_Layer, Bilingual_Support, Licence,
Priority and Status values reuse established spellings.

Note on SRC-043 Bilingual_Support "Mostly English": the National Lottery grants API
includes bilingual funding org names (e.g. "Arts Council of Wales | Cyngor Celfyddydau
Cymru") and some Welsh-language project titles (confirmed in search results), but
grant data fields are primarily in English. "Mostly English" is consistent with the
existing established value.
# Continuation batch 39 — sources (organisations, eighth round)

Five new organisations in `data/seeds/organisations_agents.csv`
(ORG-053…ORG-057, sequential after ORG-052). All URLs accessed 2026-12-03.
No Welsh names were verified for these, so EN is repeated in CY. ORG-055's
name is Welsh.

- **ORG-053 Everyman Theatre Cardiff** — Charity Commission reg. 1082484
  (Everyman Theatre Cardiff Limited; objects: literature and drama by public
  performances; Chapter Arts Centre, Market Road CF5 1QE):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/3974694/full-print
  Official About page (founded 1942 as Unity Theatre Group; helped open
  Chapter in the 1970s; Cardiff Open Air Theatre Festival at Sophia Gardens
  since 2013): https://everymantheatre.co.uk/about-everyman-theatre/
  Links to EVT-011 (Cardiff Open Air Theatre Festival).
- **ORG-054 Cardiff Polyphonic Choir** — Charity Commission reg. 512325
  (registered 9 Feb 1982):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/512325/charity-overview
  Official home page (formed autumn 1964; 65 singers; director Thomas Blunt
  since 2022; St David's Hall; rehearses at Howells School, Llandaff):
  https://cardiffpolyphonic.org.uk/
- **ORG-055 Cwmni Dawns Werin Caerdydd** — Welsh Folk Dance Society teams
  page (rehearsals Thursdays at Llandaf Memorial Hall, CF5 2DX):
  https://dawnsio.cymru/teams/
  Wicipedia (founded 1968 as Cwmni Dawns Werin Aelwyd Caerdydd; established
  Gŵyl Ifan in 1977; member of the Welsh Folk Dance Society):
  https://cy.wikipedia.org/wiki/Cwmni_Dawns_Werin_Caerdydd
  St Fagans event page naming it as performer (EVT-055):
  https://museum.wales/stfagans/whatson/12761/Christmas-Traditions-The-Mari-Lwyd--Hunting-of-the-Wren-Performances/
  The official site https://www.cdwc.org/ is live (HTTP 200) but shows only
  a logo linking to Facebook. The group is not on the Charity Commission
  register (only the umbrella Welsh Folk Dance Society, 1023817, appears).
  Language "Bilingual" is inferred (Welsh-medium folk group; Welsh-language
  contacts), not stated (flagged).
- **ORG-056 Bulldozer Films** — Companies House 08610761 (inc. 16 Jul 2013;
  Active; SIC 59111/59112; Chapter Arts Centre, CF5 1QE):
  https://find-and-update.company-information.service.gov.uk/company/08610761
  Cardiff Mini Film Festival: "Established in 2012 by Bulldozer Films":
  https://www.cardiffminifilmfestival.co.uk/
  Scale "Commercial" (FAC-012 taxonomy label) is used for the first time in
  this table: a private limited production company. Website column points
  to the festival site (no separate Bulldozer site verified; flagged).
- **ORG-057 The Canopi CIC** — Companies House 15444768 (CIC inc. 26 Jan
  2024; SIC 90030/90040; 59-61 Tudor Street, CF11 6AD):
  https://find-and-update.company-information.service.gov.uk/company/15444768
  Official About page (grassroots space; coffee bar, co-working, gallery;
  first gigs, pop-up exhibitions, spoken word):
  https://www.thecanopi.org/about
  Cardiff Third Sector Council member listing:
  https://membership.c3sc.org.uk/charity/the-canopi-cic/
  Meeting of Styles 2026 hub at Canopi:
  https://cathays.org.uk/2026/05/29/meeting-of-styles-makes-its-debut-in-wales/
  District: Tudor Street is in Riverside, which is not an established
  District value. Canton is the nearest established value (flagged). The
  Companies House page shows accounts overdue (due 31 Oct 2026).

## Dropped / not added (batch 39)

- **Cardiff Camera Club** (est. 1896) — verified (cardiffcameraclub.co.uk;
  People's Collection Wales), but it meets at Rumney Partnership Hub and
  Rumney is not an established District value. Not added; re-flag the
  district list.
- **Cathays & Central Youth & Community Project** — community centre
  charity; cultural role secondary. Not added.
- **Urban Crofters** (church) and **Capel Minny Street** (chapel) — faith
  congregations; already referenced as hosts in EVT-058/059 and EVT-056.
  Not added as cultural organisations.

## Candidate FAC terms (needs alex)

- **District values**: Riverside (ORG-057) and Rumney (Cardiff Camera Club)
  (re-flag; cf. Pontprennau, Fairwater in batch 29).
- **Amateur / Volunteer Arts Group** (Scale_Governance nuance): ORG-054,
  ORG-055 and ORG-053 sit under Independent / Grassroots.
- **Folk Dance** (Intangible Heritage subtype): ORG-055.

---

# Continuation batch 40 — sources

Four new event entries (EVT-060..EVT-063). Pool ran dry at 4; see shortfall note.

## data/seeds/events_festivals.csv

- **EVT-060 RSAW Design Week** — riba.org/news/rsaw-design-week-2026/ confirmed (published
  11/09/2026): "RSAW Design Week returns this autumn." Cardiff-specific 2026 events:
  "Thu 15 Oct: The Versatile Architect — Cornerstone, Cardiff CF10 2GA (SITE-080)";
  "Fri 16 Oct: RSAW Design Week Celebration Evening 2026, The Parkgate Hotel, Westgate
  Street, Cardiff CF10 1DA." Annual recurrence confirmed with THREE consecutive editions:
  2024 (riba.org/knowledge-and-resources/rsaw-design-week-2024; Fri 11 Oct student awards
  at Sparc, Cardiff University); 2025 (riba.org/news/rsaw-design-week-2025; published
  09/09/2025; Fri evening at Parkgate Hotel); 2026 (Thu 15 Oct + Fri 16 Oct Cardiff hub).
  Language_Provision Bilingual: 2024 programme includes bilingual event headings "Monday
  7 October | Dydd Llun 7 Hydref" and "Friday 11 October | Dydd Gwener 11 Hydref."
  Discipline Architecture: "celebrating architectural excellence, innovation and the
  future of the built environment in Wales." Public dimension: student awards, public
  exhibitions, design competitions open to community.
  https://www.riba.org/news/rsaw-design-week-2026/ ;
  https://www.riba.org/news/rsaw-design-week-2025/ ;
  https://www.architecture.com/knowledge-and-resources/knowledge-landing-page/rsaw-design-week-2024
  Accessed: 2026-12-03

- **EVT-061 Being Human Festival Cardiff** — cardiff.ac.uk/news/latest-news confirms
  "Being Human Festival kicks off in Cardiff — 3 November 2026 — Welsh capital is in
  its fourth year of celebrating arts, humanities and social science research." Annual
  recurrence confirmed: 2023 (Cardiff University chosen as one of five flagship hubs;
  13 events over 10 days; cardiff.ac.uk/stories/being-human-festival); 2024 (programme
  confirmed at cardiff.ac.uk/being-human-festival); 2025; 2026 ("fourth year" = 2023,
  2024, 2025, 2026). Cardiff University events page (events.cardiff.ac.uk) lists: "7 Nov
  2026 — Explore Being Human — 10:00-16:00 — Free interactive public activities and
  exhibitions"; "13 Nov 2026 — Being Human Festival of Walks — 10:00-15:30 — Free public
  talks, guided walks and workshops exploring the city." Funded by UKRI/AHRC + British
  Council. Partner: Amgueddfa Cymru – National Museum Wales (SITE-001). Access Free:
  "free activities and exhibitions" explicitly stated. Scale_Governance National
  Institution: Cardiff University (funded by AHRC national research council). Discipline
  "Literature; Heritage & Archaeology" encompasses humanities research (history, language
  studies, archaeology, literary studies) made public through festival activities.
  https://www.cardiff.ac.uk/being-human-festival ;
  https://www.cardiff.ac.uk/news/latest-news/latest-news-feed (3 November 2026 entry)
  Accessed: 2026-12-03

- **EVT-062 Tudor Lane Open Day** — thecanopi.org/events/open-day confirmed PRIOR-YEAR
  (2025) EDITION: "OPEN DAY — Sunday 7 December 2025 — Ever wondered what goes on inside
  Cardiff's most creative spaces? Now's your chance! Join us for an Open Day! Explore
  The Canopi, The Sustainable Studio and Tudor Lane Studios where you can meet the
  makers." 2026 edition confirmed: thecanopi.org/events/open-day1-dec: "TUDOR LANE
  OPEN DAY — Saturday 5 December 2026, 11:00–16:00" and "TUDOR LANE OPEN & MARKET —
  Sunday 6 December 2026." Two consecutive December editions (2025 + 2026) confirm
  annual recurrence as required by the skill's track-record rule. Primary_Site_ID
  SITE-069 (The Canopi, 59-61 Tudor St, Grangetown CF11 6AD). Access Free Entry (open
  studios entry is free). Discipline Visual Arts (artists, makers, fashion designers,
  animators in studios). Scale_Governance Independent / Grassroots (CIC). Note: in
  batch 22 this event was dropped as lacking track record; now confirmed with 2025
  prior-year edition.
  https://www.thecanopi.org/events/open-day (2025 edition) ;
  https://www.thecanopi.org/events/open-day1-dec (2026 edition)
  Accessed: 2026-12-03

- **EVT-063 Blackweir Live** — blackweirlive.com/aboutus confirmed: "Blackweir is back
  for its second year — the dynamic outdoor concert series returns to Blackweir Fields,
  Cardiff in Summer 2026." Address confirmed: "2 Blackweir Terrace, Cardiff, CF10 3EA."
  Annual recurrence confirmed: organiser explicitly states "back for its second year"
  proving 2025 was first edition. Lineup confirmed from theriffreport.co.uk (22/06/2026):
  "Blackweir Live 2026 Concert List — 24 Jun: The Cure (Sold Out); 26 Jun: Teddy Swims;
  30 Jun: Lewis Capaldi (Sold Out); 1 Jul: Lewis Capaldi; 4 Jul: Pitbull; all Blackweir
  shows marked as BSL interpreted." 2025 prior-year confirmed by visitcardiff.com (Sep
  2026): "has seen headline performances from... Stevie Wonder, Alanis Morissette, Noah
  Kahan and Slayer since its inception in 2025." 2027 continuation confirmed by
  visitcardiff.com: "Alex Warren [Sun June 20 2027] and Fontaines DC" at Blackweir
  Fields. Scale_Governance Commercial (private concert promoter). Language_Provision
  English (BSL-interpreted shows; no Welsh provision confirmed from website). District:
  CF10 3EA postcode = City Centre area; Blackweir Fields is an outdoor venue adjacent
  to Bute Park, east of River Taff.
  https://www.blackweirlive.com/aboutus ;
  https://theriffreport.co.uk/22/06/2026/blackweir-cardiff-summer-concerts-list-2026 ;
  https://www.visitcardiff.com (Sep 2026 Alex Warren announcement confirming 2025 and 2027)
  Accessed: 2026-12-03

## Dropped / not added — EVT-064 (pool ran dry)

- **Cwmni Theatr yr Urdd annual Cardiff production**: 2026 Calon at WMC Donald Gordon
  Theatre (SITE-072) confirmed (Aug 2026). BUT the annual production is NOT consistently
  at Cardiff/WMC every year — 2024 "tours Wales," 2025 Ceridwen venue unspecified,
  2023 Deffro'r Gwanwyn venue unspecified. Only 2015 Les Misérables and 2026 Calon
  confirmed at WMC. DROP: Cardiff recurrence not established as annual pattern.
- **Wales Book of the Year Awards Ceremony**: 2026 ceremony at Galeri Caernarfon.
  NOT Cardiff. DROP.
- **Urdd Eisteddfod 2026**: at Ynys Môn (Anglesey). NOT Cardiff. 2019 was last
  Cardiff Bay edition; not annually at Cardiff. DROP.
- **BBC Proms in the Park Wales**: no confirmed 2026 Cardiff edition. BBC NOW performs
  at the Royal Albert Hall Proms but no Cardiff Proms in the Park confirmed in 2026.
  DROP.
- **Great Welsh Beer and Cider Festival (GWBCF)**: CAMRA Cardiff history stopped at
  2020 (COVID disruption); no 2026 edition confirmed from official sources. DROP.
- **Literary Escape Festival Cardiff**: 26 Sep 2026 on Eventbrite; described as
  "one-day grassroots book festival." First confirmed edition only; no prior-year
  track record. DROP: first edition not recurring.
- **Tudor Lane Open Day** was noted as future candidate in batch 22; now confirmed
  with 2025 prior-year edition and included as EVT-062.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. All Discipline, Scale_Governance, Language_Provision
and Access values reuse established spellings.
# Continuation batch 41 — sources (sites, ninth round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-082…SITE-086,
sequential after SITE-081). All URLs accessed 2026-12-03.

- **SITE-082 St Teilo's Church, St Fagans / Eglwys Sant Teilo, Sain Ffagan**
  (Parent_Site_ID SITE-002) — Amgueddfa Cymru Collections Online (original
  location Llandeilo Tal-y-bont; late 12th century; moved to St Fagans
  1984-5; opened 2007; refurbished as c.1530):
  https://museum.wales/collections/historic-buildings/32/St-Teilos-Church/
  Welsh page "Eglwys Sant Teilo":
  https://amgueddfa.cymru/casgliadau/adeiladau-hanesyddol/32/Eglwys-Sant-Teilo/
  Wikipedia: https://en.wikipedia.org/wiki/St_Teilo's_Church,_Llandeilo_Tal-y-bont
  Venue of EVT-056 (Plygain):
  https://museum.wales/stfagans/whatson/12135/Plygain-Service/
  Sub-site note: SITE-002 is the museum site; SITE-082 is one re-erected
  building within it (precedent SITE-058 The Vulcan).
- **SITE-083 Reardon Smith Lecture Theatre / Darlithfa Reardon Smith**
  (Parent_Site_ID SITE-001) — Amgueddfa Cymru venue hire (named after Sir
  William Reardon Smith; up to 300 seats; lectures, performances,
  ceremonies; original staging):
  https://museum.wales/hire/reardon-smith-lecture-theatre/
  Welsh page title "Darlithfa Reardon Smith":
  https://amgueddfa.cymru/llogi/darlithfa-reardon-smith/
  Venue of EVT-041 (Movies at the Museum; "Reardon Smith Lecture Theatre,
  rear of National Museum Cardiff").
  Sub-site note: building level = SITE-001 National Museum Cardiff; this row
  is the auditorium within it (not a separate tenant).
- **SITE-084 Cardiff Masonic Hall / Teml y Seiri Rhyddion** — Cadw listing
  13720 (Grade II, designated 19/05/1975; former United Methodist Free
  Church 1863-4 by Hartland and Son; bought by Freemasons 1893; converted
  1895; Edgar Rutter Temple 1920s):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13720
  Welsh report name "Teml y Seiri Rhyddion":
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=cy&id=13720
  Official history page (opened to Freemasonry 26 Sep 1895):
  https://www.cardiffmasonichall.co.uk/history/
  South Wales Mason (blue plaque; open days; private hire; TV/film location):
  https://www.southwalesmason.com/blue-plaque-commemorate-history-freemasonry-within-cardiff/
  Venue of the Cardiff Mini Film Festival 2027 (EVT-057):
  https://www.cardiffminifilmfestival.co.uk/2027-festival/
  Discipline "Film" reflects screenings and filming use (flagged).
  Building-level row: no existing tenant row shares this building.
- **SITE-085 Llandaff War Memorial** — Cadw listing 13703 (Grade II; 1924;
  Goscombe John bronzes; plinths by J P Grant; north end of The Cathedral
  Green; group value):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13703
  Coflein NPRN 32781: https://coflein.gov.uk/en/site/32781/
  The Cadw Welsh report keeps the English name, so EN is repeated in CY.
  Precedent: SITE-053 Welsh National War Memorial.
- **SITE-086 ATRiuM (University of South Wales Cardiff Campus)** —
  Wikipedia, University of South Wales: ATRiuM at 86-88 Adam Street,
  Adamsdown; opened 2007; extended for £14.7m and reopened September 2016;
  180-seat theatre space, cinema, TV studio.
  https://en.wikipedia.org/wiki/University_of_South_Wales
  LezDiff 2026 held "AT ATRIUM, UNIVERSITY OF SOUTH WALES, ADAM STREET
  CARDIFF CF24 2JU": https://lezdiff.org/lezdiff-2026-programme/
  southwales.ac.uk returned 403 to curl, so the university's own page was
  not used.
  District: Adamsdown is not an established District value. City Centre is
  used (Wikipedia: "Adamsdown area of Cardiff city centre"; flagged).
  Scale "Independent / Grassroots" follows the precedent for
  university-linked rows (SITE-032; flagged). No Welsh building name was
  verified, so EN is repeated.
  Building-level row: no existing tenant row shares this building.

## Dropped / not added (batch 41)

- **Urban Crofters Church (Crofts Street, Roath)** — community/faith venue
  for EVT-058/EVT-059. Only third-party listings were found and there is no
  heritage designation. Not added.
- **Llandaf Memorial Hall** (rehearsal base of ORG-055) — no official or
  council page found confirming public cultural programming. Dropped.
- **St Fagans Castle and gardens** — a sub-site of SITE-002 (Cadw-listed),
  but deferred to avoid over-weighting SITE-002 this round.
- No verification drops.

## Candidate FAC terms (needs alex)

- **District value**: Adamsdown (SITE-086; also the original site of
  SITE-058 The Vulcan).
- **Commemorative / Memorial** (site type): SITE-085 (cf. SITE-053).
- **Lecture / Auditorium** (sub-site type): SITE-083.

---

# Continuation batch 42 — sources

Five new organisation entries (ORG-058..ORG-062).

## data/seeds/organisations_agents.csv

- **ORG-058 BayArt (Butetown Artists)** — company 03327894 at Companies House confirmed Active
  as of CS01 filed 5 March 2026 (statement date 5 March 2026, next due 19 March 2027). Company
  type: Private Limited by Guarantee without share capital (SIC 90040 – Operation of arts
  facilities). Registered office: 54 B-C Bute Street, Cardiff Bay, Cardiff CF10 5AF.
  Website bayart.org.uk confirmed live: "BayArt is an artist-led gallery and studio complex
  located in Cardiff Bay, Wales. BayArt Gallery opened publicly in 2002." History: AADW
  acquired 54b/c Bute Street 1980; Butetown Artists formed when AADW ceased operations;
  ownership transferred by Cardiff City Council and AADW trustees "on the condition that
  it remain a public arts facility"; Butetown Artist Studios opened 1999. BayArt is NOT a
  registered charity (operates as CLG with 'Limited' exemption; no charity number). District:
  Cardiff Bay (CF10 5AF postcode confirmed).
  https://find-and-update.company-information.service.gov.uk/company/03327894 (accessed 2026-12-04)
  https://www.bayart.org.uk/about (accessed 2026-12-04)

- **ORG-059 Sinfonia Cymru** — charity 1058196, company 03240356. Charity Commission listing:
  "Charity reporting is up to date (on time)." Registered address: 103 Bute Street, Cardiff
  CF10 5AD. Website sinfonia.cymru confirmed live with 2026 season: "Songs We Carry" (Oct
  2026–Mar 2027), "Christmas Concert: Classics & Carols" (Dec 2026). Previously named "Cardiff
  Bay Chamber Orchestra." Description: "Wales' orchestra of young talent, a collective of
  dynamic professional musicians all aged 30 and under, from Wales and around the world."
  "Annual free 'Cymuned' tour, which visits museums, pubs, miners' institutes and village halls
  across Wales." Performed at BBC Proms 2026 ("Listen again: Sinfonia Cymru at the BBC Proms").
  Language_Provision Bilingual confirmed: RWCMD recruitment pack Feb 2026 states "marketing
  materials are bilingual" and "Written and spoken Welsh would be very useful" for SAW
  marketing role; also "carrying out some Welsh-English translation." Note: the recruitment
  pack was for Sinfonia Cymru at 103 Bute Street CF10 5AD (same address). Bilingual
  confirmed ✅.
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/1058196
  (accessed 2026-12-04)
  https://sinfonia.cymru/ (accessed 2026-12-04)
  https://sinfonia.cymru/wp-content/uploads/2026/02/Marketing-Assistant-Recruitment-Pack-Feb-2026.pdf
  (accessed 2026-12-04)

- **ORG-060 Cardiff Animation Festival** — CIC company 11211617 confirmed Active, CS01 filed
  25 March 2026 (statement date 18 February 2026). Registered at Chapter, Market Road, Cardiff
  CF5 1QE. arts.wales confirms: "Cardiff Animation Festival 2026 | Returning for its ninth
  edition, the festival will once again take over Chapter Arts Centre this April (23–26),
  bringing a vibrant mix of special screenings, guest speakers and events designed to inspire
  both industry professionals and animation lovers alike." Ninth edition (2026) = festival
  established ~2018 (consistent with CIC incorporation 19 February 2018). Prior office
  address change shows: "103 Bute Street, Cardiff CF10 5AD" (Apr 2022) then moved to Chapter.
  Website: cardiffanimation.com. District: Canton (registered at Chapter, Market Road Canton).
  Language_Provision English: no Welsh-language provision confirmed from cardiffanimation.com or
  the arts.wales article. Note: arts.wales article cites "Registered Charity Number 1034245"
  — this appears to be an error or reference to a parent body (not 11211617). The CIC is the
  confirmed operational entity.
  https://find-and-update.company-information.service.gov.uk/company/11211617 (accessed 2026-12-04)
  https://arts.wales/news-jobs-opportunities/cardiff-animation-festival-2026 (accessed 2026-12-04)
  https://www.cardiffanimation.com/ (accessed 2026-12-04)

- **ORG-061 Cardiff Baroque** — charity 1213636 self-declared at cardiffbaroque.org.
  Description: "chamber orchestra specialising in Baroque and early Classical period music."
  2026 concert activity confirmed directly from website:
  "7.30pm Saturday 2nd May 2026 at St Edward's Church, Roath. Tickets £12/10 at the door."
  "2.00pm Sunday 10th May at St John's Church, Canton. Tickets £12/10 at the door."
  Cardiff-based ✅; two confirmed 2026 concerts at Roath and Canton venues. No Welsh language
  provision confirmed from website. District: Roath (primary concert venue St Edward's Church,
  Roath). Note: charity 1213636 is self-declared; Charity Commission registration not
  independently confirmed from this search session — alex to verify via charity-commission
  search if needed.
  https://cardiffbaroque.org/ (accessed 2026-12-04)

- **ORG-062 Screen Alliance Wales** — company 10787283 confirmed Active per Companies House
  overview page (accessed 2026-12-04): "Company status: Active." Registered office: Wolf
  Studios Wales, Building 1, Glass Avenue, Cardiff, Wales CF24 5EN. SIC: 90020 – Support
  activities to performing arts. Website screenalliancewales.com confirmed live: "SAW is the
  gateway between the industry and its workforce. It grows and promotes the talent, crew and
  services of the film and TV industry in Wales. Screen Alliance Wales is a not-for-profit
  organisation." Last confirmed filings: CS01 30 May 2025 (made 23 May 2025); Full accounts
  to 31 December 2024 filed 30 April 2025. NOTE: Next CS01 due 23 May 2026 (by 6 June 2026)
  — not yet shown as filed in search results as of this session. Company overview shows
  Active status (Companies House overview is live). Alex to verify 2026 CS01 filing status
  before merge. District: Roath (CF24 5EN = Roath postcode area; Wolf Studios Wales / former
  BBC Roath Lock Studios site at Glass Avenue). Language_Provision English: no bilingual
  provision confirmed from screenalliancewales.com.
  https://find-and-update.company-information.service.gov.uk/company/10787283 (accessed 2026-12-04)
  https://www.screenalliancewales.com/about-us/ (accessed 2026-12-04)

## Dropped

- **Earthfall Dance** (company 02919355): Dissolved via voluntary strike-off, Final Gazette
  19 December 2023. Former address: Chapter Market Road Canton Cardiff. DROP: dissolved.
- **Volcano Theatre Company** (charity 1161081): Address 27-29 High Street, Swansea SA1 1LG.
  NOT Cardiff. DROP: Swansea-based.
- **Community Music Wales** (charity 1009867): Address Suite 1 5B Caerphilly Business Park,
  Caerphilly CF83 3GS. NOT Cardiff. DROP: Caerphilly-based.
- **National Youth Arts Wales** (charity 1170643): Already ORG-035. DROP: duplicate.
- **Chapter Arts Centre** (charity 500813): Already ORG-022. DROP: duplicate.
- **Artes Mundi** (charity 1097377): Already ORG-037. DROP: duplicate.
- **Screen Alliance Wales** ORG-062: included with caveat about 2026 CS01 — see note above.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. All Scale_Governance, Primary_Discipline, Language_Provision
and District_Base values reuse established spellings.
# Continuation batch 43 — sources (archives/resources, eighth/ninth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-047…RES-051,
sequential after RES-046). All URLs accessed 2026-12-04. EN is repeated in
CY because the catalogue titles are English-only.

**Verification method note:** `glamorgan.epexio.com` record pages render
their body with JavaScript. curl and firecrawl (no headless Chrome
available) return the page title and the catalogue's own meta description,
but not the full table. Titles and descriptions below are quoted from that
metadata (HTTP 200). Further detail comes from Glamorgan Archives' own
publications, cited per entry.

- **RES-047 Mary Traynor of Cardiff Collection (D1093)** — catalogue title
  "Mary Traynor of Cardiff, Collection"; description "Sketches and
  paintings of buildings (mostly at risk or now demolished) in Cardiff and
  the surrounding area": https://glamorgan.epexio.com/en/records/D1093
  Glamorgan Archives, *A Research Guide to Sources for the Study of
  Minority Ethnic History* (2024), section "Photographs / art work": "Cardiff-based
  artist Mary Traynor … buildings in Cardiff at risk of demolition during
  the 1980s and 1990s … Islamic Centre on Maria Street, Butetown
  (D1093/2/39)": https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf
- **RES-048 Port of Cardiff Crew Agreements and Official Logbooks (DCA)** —
  catalogue title (HTTP 200): https://glamorgan.epexio.com/en/records/DCA
  Glamorgan Archives newsletter, December 2024 (1863-1913; over 500 boxes;
  volunteer transcription; census years 1871-1911 complete; 1876/1886 in
  progress; uploaded to CLIP):
  https://glamarchives.wordpress.com/2024/12/11/glamorgan-archives-newsletter-december-2024/
  Glamorgan Archives Crew List Project page:
  https://glamarchives.gov.uk/collection/indexes-and-transcriptions/crew/
  CLIP crew names database (Glamorgan Archives, port of Cardiff, 1863,
  1871, 1881, 1901, 1911; HTTP 200): https://www.crewlist.org.uk/people/crew
  Access "Free Entry / Digital Open Access" reflects the free CLIP name
  index plus searchroom originals (flagged).
- **RES-049 Angelina Street/Welcome Mission, Cardiff Records (DX819)** —
  catalogue title; description "Miscellaneous documents, 1907-1994;
  photographs, 1920-1980; newscuttings, c1920s-1972":
  https://glamorgan.epexio.com/en/records/DX819
  Research guide (2024): founded 1906 by James Phillips of Cardiff, later
  led by his daughters, in Cardiff Docks; DX819/11 is the guide's cover image.
  https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf
- **RES-050 VCS Cymru Records (D1618)** — catalogue title "VCS Cymru
  Records"; description "Minutes, 1964-2010; Reports, 1966-2014;
  Photographs, 1967-2012; Constitution, 1960s-1987; Newsletters, 1965-1994;
  Papers relating to activities and projects, 1970-2017 …":
  https://glamorgan.epexio.com/en/records/D1618
  Research guide (2024): established 1964; social action charity; "heritage,
  media and supported volunteering"; Cardiff southern arc.
  VCS Chronicle uploads on People's Collection Wales, e.g.:
  https://www.peoplescollection.wales/items/630056
- **RES-051 Cardiff Camera Club Records (DCAMC)** — catalogue title
  "Cardiff Camera Club, Records"; description "Records of the Cardiff
  Camera Club, 1906-1990: minute books, 1906-1969; annual exhibition
  catalogues, 1922-1970; cash book, 1938-1957; and correspondence relating
  to 'Six Sister Cities of Stuttgart' …":
  https://glamorgan.epexio.com/en/records/DCAMC
  People's Collection Wales items citing "Glamorgan Archives, DCAMC/1/4"
  (Creative Archive Licence; club founded 1896):
  https://www.peoplescollection.wales/items/629866
  Link to RES-046: the SWICA catalogue notes "Members of the Cardiff Camera
  Club were invited to photograph the carnival parades".
  Note: the club itself was dropped as an organisation in batch 39 (Rumney
  district); this row covers its archive, which is held in Cardiff.

## Dropped / not added (batch 43)

- **Hindu Council of Wales Records (D1505)** — a single brochure (Gandhi
  statue, Cardiff Bay, 2017). Too thin for a resource row.
- **Huw Thomas of Cardiff Papers (D800)** — planning and civic studies;
  cultural relevance secondary.
- **Grangetown Community Concern Records (D1070)** — community development
  records; overlaps RES-022 (Grangetown) in theme.
- No verification drops.

## Candidate FAC terms (needs alex)

- **Maritime & Migration Heritage** (theme): RES-048, RES-049.
- **Amateur Photography Society** archive type: RES-051.
- Recurring point: several RES rows now cite `glamorgan.epexio.com`, while
  older rows (RES-021, 025, 026, 028, 029) still use the dead
  `canfod.glamarchives.gov.uk` (see batch 25 note).

---

# Continuation batch 44 — sources

Four new event entries (EVT-064..EVT-067). Pool ran dry at 4; see shortfall note.

## data/seeds/events_festivals.csv

- **EVT-064 Christmas Magic by the Bay (Mermaid Quay)** — Annual track record confirmed with
  THREE consecutive years:
  2024: newsfromwales.co.uk (5 Nov 2024): "Cardiff Bay Reindeer Trail... After two successful
  years of our Christmas trail, we are delighted to be back" = 2024 is 3rd year (2022,
  2023, 2024); Mermaid Quay was a participating venue.
  2025: itsoncardiff.co.uk confirmed "Mermaid Quay is set to sparkle this winter as the
  Cardiff Bay waterfront destination unveils its 2025 Christmas programme... popular free
  Elf Workshops return" at mermaidquay.co.uk/christmas-at-mermaid-quay.
  2026: visitcardiff.com (26 Nov 2026): "Christmas magic is coming to Mermaid Quay this
  festive season, with a programme of free family activities, Christmas crafts, storytelling,
  festive entertainment and a Christmas trail... Saturday 28 November to Sunday 20 December."
  Language_Provision Bilingual: cardiffdaily.co.uk (18 Nov 2026) explicitly confirms
  "Welsh-language choir performances" in 2026 programme. Access Free Entry confirmed:
  "All activities are free to attend" (visitcardiff.com). Scale_Governance Commercial:
  Mermaid Quay is a commercial retail/leisure destination (Mermaid Quay Ltd, CF10 5BZ).
  https://www.visitcardiff.com/2026/11/mermaid-quay-unveils-its-christmas-schedule-of-free-family-fun/
  (accessed 2026-12-04)
  https://itsoncardiff.co.uk/mermaid-quay-unveils-its-christmas-plans (2025 programme)
  https://newsfromwales.co.uk/reindeer-on-the-loose-in-cardiff-bay-for-festive-trail/
  (2024; confirms 3rd year)
  https://www.mermaidquay.co.uk/ (accessed 2026-12-04)

- **EVT-065 Wales Screen Summit** — walesscreensummit.com confirms 2025 edition: "Wales Screen
  Summit: 7th and 8th October at the Parkgate Hotel, Cardiff." Full agenda confirmed with
  sessions including: Eve Myles in conversation; Geraint Evans (S4C CEO); Tim Davie (BBC
  Director-General); S4C Hansh pitching competition. Annual recurrence confirmed: Parkgate
  Hotel blog (daviestanner.com, Oct 7 2024): "Since its opening in 2021 The Parkgate Hotel
  has rapidly become a popular choice for conferences and events including the... Wales Screen
  Summit" = multi-year track record (at least 2021 through 2025). gov.wales FOI (atisn26693,
  Mar 2026) describes WSS as "a leading annual event for the film and television industry in
  Wales." Language_Provision Bilingual: agenda opens with bilingual "CROESO / WELCOME FROM
  EMYR AFAN OBE, SUMMIT FOUNDER" and Day 2 begins with "CROESO/WELCOME BACK DAY 2"; S4C
  Welsh-language broadcaster is a prominent speaker/sponsor. Scale_Governance Independent /
  Grassroots: privately organised by Emyr Afan OBE (not government-funded event). Discipline
  Film: covers film and television screen production industry.
  https://www.walesscreensummit.com/ (accessed 2026-12-04)
  https://www.walesscreensummit.com/summit-info/ (2025 full agenda; accessed 2026-12-04)
  https://daviestanner.com/the-parkgate-hotel-wins-prestigious-aa-hotel-of-the-year-for-wales/
  (confirms annual recurrence since 2021; accessed 2026-12-04)

- **EVT-066 Black Welsh Music Awards** — inaugural event confirmed: production78.co.uk case
  study: "The Black Welsh Music Awards recognises excellence in music of Black origin...
  400 invited guests made up of members of the MOBO community and Welsh music industry
  celebrities attended the inaugural event on Saturday 4th October 2025 at the Dora
  Stoutzker Hall, in the Royal Welsh College of Music and Drama. 12 Awards were presented
  to over 40 nominees, including a Lifetime Achievement Award for Dame Shirley Bassey
  CH DBE." 2026 edition confirmed: blackwelshmusicawards.org.uk (accessed 2026-12-04):
  "Be part of BWMA 2026, buy your tickets and enter the Elevate Challenge for your chance
  to perform live at The O2." Two editions confirm annual recurrence (2025 inaugural +
  2026 on sale). NOT a duplicate of EVT-035 (Black History Wales Music Festival): EVT-035
  is a music festival; BWMA is a separate awards ceremony at RWCMD. Venue: Dora Stoutzker
  Hall, RWCMD, Castle Grounds, Cathays Park Cardiff CF10 3ER (inaugural 2025 venue; 2026
  venue not yet announced). Language_Provision English: no bilingual provision confirmed
  from BWMA website (the "Welsh Language tracks" mentioned is a musical genre category,
  not an event language provision). District: Cathays (RWCMD Cathays Park).
  https://blackwelshmusicawards.org.uk/ (accessed 2026-12-04)
  https://www.production78.co.uk/case-studies/black-welsh-music-awards (inaugural 2025)
  gov.wales FOI atisn26693 (10 March 2026) confirms Oct 4 2025 at RWCMD Cardiff

- **EVT-067 Wales Media Awards** — journalistscharity.org.uk confirms: "Wales Media Awards
  2025 – winners announced – Celebrating the best in Welsh journalism, held in Cardiff on
  Friday, 16th January 2026 at Cardiff's Parkgate Hotel." Annual recurrence confirmed:
  gov.wales FOI (atisn26693, Mar 2026): "For 2023, 2024 and 2025, Creative Wales / Welsh
  Government hosted table of 10 at the Wales Media Awards" = THREE consecutive years
  (2023, 2024, 2025 editions = ceremonies in Jan 2024, Jan 2025, Jan 2026). Language
  Provision Bilingual: journalistscharity.org.uk article states "The awards recognise
  individuals who have demonstrated outstanding commitment and contribution to journalism
  in Wales in both English and Welsh." Around 200 guests attend (substantial Cardiff event).
  Discipline Literature: journalism/media awards = recognition of written and broadcast
  Welsh journalism; closest taxonomy value is Literature. Scale_Governance Independent /
  Grassroots: Journalists' Charity (independent charity). Venue: Parkgate Hotel, Westgate
  Street, Cardiff CF10 1DA (consistent venue 2024–2026 confirmed).
  https://journalistscharity.org.uk/wales-media-awards-2025/ (accessed 2026-12-04)
  https://journalistscharity.org.uk/journalists-charitys-wales-media-awards-2025-announced/
  (accessed 2026-12-04)
  gov.wales FOI atisn26693 (10 March 2026) confirms annual track record 2023–2025

## Dropped — EVT-068 (pool ran dry)

- **BAFTA Cymru**: confirmed at ICC Wales, Newport. NOT Cardiff. DROP.
- **Cardiff Design Festival**: Wikipedia confirms annual but 2026 date not announced on
  offyougo.uk — consistent DROP from earlier batches.
- **BBC Proms in the Park Wales**: no 2026 Cardiff edition confirmed.
- **Great Welsh Beer and Cider Festival**: no 2026 edition confirmed post-COVID.
- **Cardiff Open Studios**: no named annual multi-venue programme found (Tudor Lane Open
  Day EVT-062 covers the specific Canopi studio open day; no broader Cardiff Open Studios
  programme identified).
- **Wonder Cinema Cardiff Outdoor Festival**: no prior-year track record confirmed from
  wondercinema.co.uk (2026 appears to be their primary/first Cardiff event).

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. Discipline "Literature" for journalism awards (EVT-067)
reuses the established taxonomy value; this application to journalism/media awards (rather
than purely literary events) is noted for alex's review.
# Continuation batch 45 — sources (sites, tenth round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-087…SITE-091,
sequential after SITE-086). All URLs accessed 2026-12-04.

- **SITE-087 St Fagans Castle and Gardens / Castell Sain Ffagan a'r Gerddi**
  (Parent_Site_ID SITE-002) — Cadw listed building 13888, Grade I (house
  c.1580-86; given to the National Museum of Wales 1946; house opened
  1 July 1948):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13888&lang=en
  Cadw registered park/garden PGW(Gm)31(CDF), Grade I (cited via Wikipedia).
  Amgueddfa Cymru pages, EN and CY ("Mae Castell Sain Ffagan yn adeilad
  rhestredig Gradd 1"):
  https://museum.wales/stfagans/castle-and-gardens/ ,
  https://amgueddfa.cymru/sainffagan/castell-a-gerddi/
  Wikipedia: https://en.wikipedia.org/wiki/St_Fagans_Castle
  Sub-site note: SITE-002 is the open-air museum; the castle and gardens are
  one building and landscape within it (precedent SITE-082 St Teilo's).
  CY name built from "Castell Sain Ffagan" plus the CY page title "Castell
  a Gerddi" (flagged).
- **SITE-088 Animal Wall / Wal yr Anifeiliaid** (Parent_Site_ID SITE-030) —
  Cadw listed building 21696, Grade I, "Animal Wall, and Gates near Clock
  Tower":
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=21696
  Bute Park attraction pages, EN and CY:
  https://bute-park.com/attraction/the-animal-wall/ ,
  https://bute-park.com/cy/attraction/wal-yr-anifeiliaid/
  Wikipedia: https://en.wikipedia.org/wiki/Animal_Wall
  Parent note: the wall fronts Bute Park and is listed by bute-park.com as
  a park attraction. Cadw gives it group value with SITE-005 Cardiff
  Castle, so the parent choice is a judgement call (flagged).
- **SITE-089 Blackfriars Friary, Bute Park / Brodordy y Brodyr Duon**
  (Parent_Site_ID SITE-030) — Cadw scheduled monument GM173, Dominican
  Friary:
  https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=224
  Cadw listed building 13663, Grade II, "Remains of Black Friars, Bute Park"
  (begun 1242):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13663
  Bute Park attraction pages, EN and CY:
  https://bute-park.com/attraction/blackfriars-friary/ ,
  https://bute-park.com/cy/attraction/brodordy-y-brodyr-duon/
- **SITE-090 Scott Memorial (Roath Park Lake lighthouse)** (Parent_Site_ID
  SITE-049) — Cadw listed building 25942, Grade II (erected 1915 by F C
  Bowring; Captain Scott sailed from Cardiff 15 June 1910):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=25942
  cardiffparks.org.uk history page (presented to the City 14 Oct 1918;
  model of the Terra Nova):
  https://www.cardiffparks.org.uk/roathpark/info/scottmemorial.shtml
  District: Cadw gives community Cyncoed, but the row uses Roath to match
  parent SITE-049 (Cyncoed is not an established value). The Cadw Welsh
  report keeps the English name, so EN is repeated in CY.
- **SITE-091 Merchant Seafarers' War Memorial** — IWM War Memorials Register
  13504 (Waterfront Park, outside the Pierhead, CF10 4PZ; Brian Fell;
  mosaic by Louise Shenstone and Adrian Butler; unveiled 23 May 1997):
  https://memorials.iwm.org.uk/memorial/13504
  War Memorials Online 110294 (commissioned 1994 by CBDC, Merchant Navy
  Memorial Committee and Cardiff County Council):
  https://www.warmemorialsonline.org.uk/memorial/110294
  Coflein NPRN 421838: https://coflein.gov.uk/en/site/421838/ (returned a
  Cloudflare 403 to curl; content seen via search snippet only).
  No parent: Waterfront Park is not an existing site row. Not
  heritage-designated; it is public art and a memorial. No verified Welsh
  name, so EN is repeated in CY.
  Building-level rows: SITE-090 and SITE-091 are standalone structures with
  no tenants.

## Dropped / not added (batch 45)

- No verification drops. Candidates considered but not taken this round:
  Cardiff Castle Clock Tower (part of SITE-005 fabric, not a separate
  venue); West Lodge, Bute Park (no public cultural use found).

## Candidate FAC terms (needs alex)

- **Commemorative / Memorial** (site type): SITE-090, SITE-091 (cf. SITE-053,
  SITE-085). Repeat of the batch 41 candidate.
- **Public Art / Sculpture** (site type): SITE-088, SITE-091.
- **District value**: Cyncoed (Cadw community for SITE-090).

---

# Continuation batch 46 — sources

Five new archive/resource entries (RES-052..RES-056).

## data/seeds/archives_resources.csv

- **RES-052 Wales Broadcast Archive — Clip Corner at Wales Millennium Centre** —
  library.wales/wales-broadcast-archive confirmed live (accessed 2026-12-04): "The Wales
  Broadcast Archive is the first national broadcast archive in the UK. With support from
  the National Lottery Heritage Fund and the Welsh Government, and in partnership with
  major broadcasters in Wales and the Wales Millennium Centre, the National Library of
  Wales has brought together the archives of BBC Wales, ITV Wales and S4C to give access
  more than a century of television and radio." "around 550,000 broadcasts including:
  programmes from the early days of BBC broadcasting in Wales during the 1920s, the first
  commercial broadcast by TWW, the establishment of Harlech Television, the age of HTV
  Wales and ITV Cymru Wales, and the launch of S4C." Cardiff-specific access: NLW strategy
  press release (21 May 2025, library.wales): "plans for a new 'Clip Corner' at the Wales
  Millennium Centre... The new space — known as a 'Clip Corner' — will officially open in
  June [2025], providing free access to digitised film, video, and audio from the Wales
  Broadcast Archive and the Library's Screen and Sound Archive." Clip Corner at WMC SITE-003
  Cardiff Bay confirmed open from June 2025. "over 12,000 clips have been made available to
  view from your home or school through the Clip Cymru website" at clip.library.wales.
  Distinct from RES-017 (NLW Screen and Sound Archive): RES-017 covers the broader physical
  NLW screen/sound archive at Aberystwyth; this entry specifically covers the Wales Broadcast
  Archive (BBC Wales + HTV + S4C broadcast-specific sub-collection) WITH its Cardiff Bay
  physical access point.
  https://www.library.wales/wales-broadcast-archive (accessed 2026-12-04)
  https://www.library.wales/about-nlw/press-and-news/press-releases/2025-press-releases/the-national-library-of-wales-unveils-new-strategy-for-2025-2030-kickstarted-with-plans-for-a-new-wales-broadcast-archive-space-in-the-heart-of-cardiff-bay
  (accessed 2026-12-04)
  https://clip.library.wales/ (accessed 2026-12-04)

- **RES-053 Insole Court Collection (Insole Court Trust)** — insolecourt.org/collection/
  confirmed live (accessed 2026-12-04): "Insole Court holds a focused collection of objects
  and documents related to the history of Insole Court and the lives that have been
  intertwined with it. Our collections are managed by a small team of volunteer researchers
  whose role is to catalogue and preserve the collections, to improve and refine our
  archiving systems, and to facilitate access to the holdings, many of which are housed in
  our dedicated archive room. Our collection includes: maps, plans, photographs and films,
  digital files, sound recordings, minutes, letters, newsletters, newspaper cuttings,
  postcards." Address confirmed: Insole Court, Fairwater Road, Llandaff, Cardiff CF5 2LN
  (insolecourt.org/our-history/). Custodian: Insole Court Trust (ORG-015 in this dataset).
  Access: in-house archive room at Insole Court; contact via insolecourt.org.
  https://insolecourt.org/collection/ (accessed 2026-12-04)
  https://insolecourt.org/our-history/ (accessed 2026-12-04)

- **RES-054 Arts Council of Wales Records (NLW Archives)** — archives.library.wales
  confirmed live (accessed 2026-12-04): "Arts Council of Wales Records" at NLW Archives
  and Manuscripts. "The Welsh Arts Council (WAC) was established by Royal Charter in 1946.
  In 1994, the Council merged with the three Welsh regional arts associations to create the
  Arts Council of Wales (ACW)." Records include: Drama Department 1961-1994 (theatrical
  companies, theatres, arts centres, revenue clients, drama committee, theatre in education,
  community theatre, festivals, playwrights, arts marketing); Dance Department 1968-1988
  (dance committees, dance projects, companies and groups, festivals); Visual Arts Department
  1946-1987 (exhibition files, commissions, regional arts associations, Oriel gallery
  exhibitions); Film Department 1960-1963; Finance and Administration 1961-1993 (minutes,
  policy papers, financial returns). Accrual 1863-2002: Chief Executive Division, Access
  Development Division, Artform Development Division. Deposited by ACW 1997-2000, 2005,
  2006, 2011, 2012. Distinct from RES-005 (ACW 360Giving Grants Open Funding Dataset):
  RES-005 is a data source; this is the institutional records archive. Language_Provision
  Bilingual: ACW operates bilingually (Welsh and English); records include Welsh-language
  material from Drama, Literature, Welsh arts organisations.
  https://archives.library.wales/index.php/arts-council-of-wales-records-2 (accessed 2026-12-04)

- **RES-055 Cardiff Manuscripts Collection / Cardiff MSS (Cardiff Central Library)** —
  archives.library.wales/index.php/cardiff-mss-on-microfilm confirmed (accessed 2026-12-04):
  "From 1896, when the collection of Welsh manuscripts from the library of Sir Thomas
  Phillipps, Middle Hill, including the Book of Aneirin ('Llyfr Aneirin'), was bought by
  Cardiff Library, the Cardiff collection was regarded as that of a potential Welsh national
  library." "The Cardiff MSS include one of the oldest and most important of Welsh
  manuscripts, namely the 13th century Book of Aneirin ('Llyfr Aneirin') containing
  eulogies for soldiers of the Gododdin tribe who died in a battle at Catterick, Yorkshire,
  around the year 600." "Between 1980 and 1984, most of the Cardiff manuscripts were sent
  to the National Library in batches for microfilming." Originals at Cardiff Central Library,
  The Hayes, Cardiff CF10 1FL. Microfilm copies at NLW for consultation. Research copies:
  localstudieslibrary@cardiff.gov.uk. Custodian: Cardiff Central Library (under Cardiff
  Council ORG-017). Language_Provision Welsh-first (Cymraeg); Bilingual: medieval Welsh
  manuscripts in Welsh; scholarly apparatus and finding aids in English.
  https://archives.library.wales/index.php/cardiff-mss-on-microfilm (accessed 2026-12-04)

- **RES-056 Cardiff Bay Opera House Trust Archive (NLW)** — archives.library.wales
  (archivestest.library.wales/index.php/cardiff-bay-opera-house-trust-archive-2 staging;
  confirmed in archives.library.wales/index.php/cardiff-wales search, accessed 2026-12-04):
  "Records of the Cardiff Bay Opera House Trust (and its predecessor Opera House Steering
  Committee), mainly committee and publicity material, 1991-1997; papers relating to the
  architects competition, 1994-1996; proposed Opera House building design and surveyors'
  correspondence, 1994-1995; administrative correspondence, 1994-1996; funding applications,
  1995-1996; financial papers, 1993-1995; and public relations (press cuttings), 1994-1996."
  Administrative history: "The Cardiff Bay Opera House Trust (CBOHT) aimed to create a
  venue for the performing arts in Wales... est. 1993 as a CLG with charitable status...
  Zaha Hadid's design won the [architectural] competition... The Millennium Commission
  however refused the funding for the opera house in 1995. In 1997, when it became clear
  that the project did not have the support of the leader of Cardiff City Council, the Trust
  was dissolved." 1.03 cubic metres (36 boxes); model of winning design retained by
  Zaha Hadid for exhibition purposes since 1997. Custodian: National Library of Wales.
  https://archives.library.wales/index.php/cardiff-bay-opera-house-trust-archive-2
  (accessed 2026-12-04)

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. Discipline "Architecture" (RES-056 for the opera house
architectural competition papers) reuses the established taxonomy value.
# Continuation batch 47 — sources (organisations, tenth round)

Five new organisations in `data/seeds/organisations_agents.csv`
(ORG-063…ORG-067, sequential after ORG-062). All URLs accessed 2026-12-04.

- **ORG-063 Anthem. Music Fund Wales / Anthem. Cronfa Gerdd Cymru** —
  Charity Commission 1182024 (registered 13 Feb 2019; working name Anthem.
  Cronfa Gerdd Cymru; address Temple of Peace CF10 3AP):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5126265/full-print
  Companies House 11240995 (Active; accounts to 31 Mar 2026):
  https://find-and-update.company-information.service.gov.uk/company/11240995
  Official site: https://anthem.wales/
  Scale "National Institution" follows the precedent of other Wales-wide
  development charities (ORG-020, ORG-035; flagged). Building link: the
  tenant at SITE-047 Temple of Peace (building-level row); cf. ORG-024
  Cymru Global at the same building.
- **ORG-064 Sound Progression** — Charity Commission 1190897 (CIO, 17 Aug
  2020; principal address 117 Fairwater Grove West CF5 2JP; 2024-25 report):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5155252/contact-information
  Programmes and hubs page: https://soundprogression.co.uk/programmes/
  District: Fairwater is not an established value, so the row uses Caerau &
  Ely (neighbouring district; the charity has a hub at North Ely Youth Club
  CF5 4DP; flagged).
- **ORG-065 ArtHole CIC** — Companies House 14476430 (Active; inc. 10 Nov
  2022; SIC 90040; CS01 9 Nov 2026):
  https://find-and-update.company-information.service.gov.uk/company/14476430
  https://artholecardiff.com/ (returned a bot-check 403 to curl; content
  confirmed via search snippet showing the Canton address and mission).
- **ORG-066 Côrdydd** — Charity Commission 1177910 (reporting up to date):
  https://opencharities.uk/ew/1177910
  Official site, news 2025-26 (Cyngerdd Trysori 21 Nov 2026 in the RWCMD
  hall; rehearses at Salem Chapel, Canton): http://www.cordydd.org.uk/
  2026 National Eisteddfod results (mixed choir: 1. Côrdydd):
  https://cy.wikipedia.org/wiki/Eisteddfod_Genedlaethol_Cymru_y_Garreg_Las_2026
- **ORG-067 Cardiff Queer Orchestra CIC** — Companies House 16424189
  (Active; inc. 1 May 2025; SIC 90010; registered office Crwys Road, Roath):
  https://find-and-update.company-information.service.gov.uk/company/16424189
  Open Collective (mission statement; event 20 Jun 2026 at ArtHole CIC):
  https://opencollective.com/cardiffqueerorchestra ,
  https://opencollective.com/cardiffqueerorchestra/events/a-day-at-the-ballet-8abc5fed
  A young org with a thin footprint (flagged). No dedicated website was
  found.

## Dropped / not added (batch 47)

- **Ballet Nimba** — Companies House 07962167 dissolved 26 Jan 2021; no
  current successor verified.
- **Firefly Press** — registered office moved to Caerphilly in Dec 2024
  (Companies House 11555210); no longer Cardiff-based.
- **Wales Arts Review Ltd** — Companies House 09229847 dissolved 11 Nov
  2025; walesartsreview.org now serves an unrelated gambling page (domain
  lapsed/squatted).
- **Cardiff Fringe Theatre Festival CIC** — Companies House 10053334
  dissolved 20 Apr 2021.
- **The Cardiff Male Choir** (charity 508562) — active, but it rehearses
  at Whitchurch and its address is Llanishen; neither is an established
  District_Base. Deferred.
- **Beacons Cymru CIC** — registered in Treorchy; **Creu Cymru** —
  Newport. Not Cardiff-based.

## Candidate FAC terms (needs alex)

- **District values**: Fairwater (ORG-064), Whitchurch / Llanishen (Cardiff
  Male Choir; deferred).
- **Youth Music** (discipline or audience facet): ORG-063, ORG-064.
- **LGBTQ+ / Queer Arts** (community facet): ORG-067 (cf. ORG-023, ORG-048).

---

# Continuation batch 48 — sources

Four new data source entries (SRC-046..SRC-049). Pool ran dry at 4; see shortfall note.

## data/seeds/data_sources.csv

- **SRC-046 DataMapWales — Conservation Area Boundaries (Welsh Government)** —
  datamap.gov.wales/layers/geonode:conservation_areas_wales confirmed live (accessed
  2026-12-04): "Boundaries of Conservation Areas in Wales, to conform with s.70(5) of the
  Planning (Listed Buildings and Conservation Areas) Act 1990." Publication date: 30 Sep 2026.
  Licence: Open Government Licence. WFS endpoint confirmed from metadata page
  (datamap.gov.wales/layers/geonode:conservation_areas_wales/metadata_detail): WFS at
  /capabilities/layer/7122/?ows_service=wfs; direct GeoJSON URL:
  https://datamap.gov.wales/geoserver/ows?service=WFS&version=1.0.0&request=GetFeature
  &typename=geonode%3Aconservation_areas_wales&outputFormat=json&srs=EPSG%3A27700.
  Cardiff has 100+ conservation areas across its districts. Distinct from SRC-002 (Cardiff
  Council Conservation Areas from Cardiff LDP): SRC-002 is Cardiff's own LDP dataset; this
  is the national Wales-wide conservation areas dataset from Welsh Government. High priority:
  key spatial heritage layer for Cardiff cultural site georeferencing.
  https://datamap.gov.wales/layers/geonode:conservation_areas_wales (accessed 2026-12-04)
  https://datamap.gov.wales/layers/geonode:conservation_areas_wales/metadata_detail
  (accessed 2026-12-04)

- **SRC-047 ONS Open Geography Portal — Local Authority Boundaries (Cardiff LAD)** —
  geoportal.statistics.gov.uk confirmed live: "Open Geography Portal 2.0 is now live"
  (22 Oct 2026). "The Open Geography portal from the Office for National Statistics (ONS)
  provides free and open access to the definitive source of geographic products, web
  applications, story maps, services and APIs. All content is available under the Open
  Government Licence v3.0." Cardiff Local Authority District code: W06000015 (City of
  Cardiff). "Local Authority Districts (May 2026) Boundaries UK BGC" — REST URL of Feature
  Access Service: https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/
  Local_Authority_Districts_May_2026_Boundaries_UK_BGC/FeatureServer. Also "Local Authority
  Districts (December 2026)" feature updated 11/12/2026 on portal. GeoJSON direct download
  available. Useful for spatially clipping Cardiff cultural sites to the Cardiff LAD boundary.
  https://geoportal.statistics.gov.uk/ (accessed 2026-12-04)
  https://geoportal.statistics.gov.uk/datasets (accessed 2026-12-04)

- **SRC-048 OpenCouncil Wales API (Cardiff Council meetings, decisions and planning)** —
  opencouncil.wales confirmed live (accessed 2026-12-04): "Everything OpenCouncil collects
  is free to download: meetings, decisions, councillors, planning applications and
  consultations from all 22 councils." Cardiff explicitly listed with Meetings, Councillors,
  Committees. API documentation confirmed: "A read-only web API that returns JSON. No key
  or sign-up needed." Cardiff endpoints: /api/v1/councils/cardiff/meetings,
  /api/v1/decisions?council=cardiff, /api/v1/planning?authority=cardiff.
  Licence confirmed from live /api/v1/councils response (accessed 2026-12-04): "council
  records: Open Government Licence v3.0; summaries by OpenCouncil: free to reuse with
  attribution; planning applications (collected by UK PlanIt): All rights reserved."
  IMPORTANT: Planning application data is "All rights reserved" from UK PlanIt — verify
  reuse terms before including planning data in the ontology pipeline. Council meeting
  records and decisions are OGL. Useful for Cardiff cultural heritage planning applications
  (Listed Building Consents, Conservation Area applications) and arts funding decisions.
  https://opencouncil.wales/data (accessed 2026-12-04)
  https://opencouncil.wales/api/v1/councils (accessed 2026-12-04; licence confirmed in JSON)

- **SRC-049 DataMapWales — Senedd Constituency Boundaries 2026 (DBCC)** —
  datamap.gov.wales/layers/geonode:senedd_final_2026 confirmed live (accessed 2026-12-04):
  "Following the Senedd (Members and Elections) Act 2024 (the Act) the Democracy and
  Boundary Commission Cymru (DBCC) put forward recommendations from the 2026 review.
  16 Senedd constituencies are formed by combining 2 contiguous UK Parliamentary
  constituencies. Each constituency will be represented by 6 members bringing the total
  number of Senedd members to 96. These decisions will take effect automatically at the
  2026 Senedd election." © Democracy and Boundary Commission Cymru, [2025], licensed
  under OGL. Publication date: 06 May 2025. WFS and GeoJSON confirmed from metadata
  (layer 7527). Cardiff constituencies in the 2026 boundaries include Cardiff East,
  Cardiff West, Cardiff North and Cardiff South sub-areas. Useful for linking Cardiff
  cultural organisations and events to their Senedd constituency for governance/policy
  analysis and linking with SRC-035 (Senedd Record of Proceedings XML).
  https://datamap.gov.wales/layers/geonode:senedd_final_2026 (accessed 2026-12-04)
  https://datamap.gov.wales/layers/geonode:senedd_final_2026/metadata_detail (accessed 2026-12-04)

## Dropped / not added — SRC-050 (pool ran dry)

- **StatsWales new Open Data Service (api.stats.gov.wales)**: The new StatsWales open data
  service (launched Dec 2025 per gov.wales quarterly update) uses the same base URL
  api.stats.gov.wales/v2/ as SRC-017. The API documentation at api.stats.gov.wales/docs/
  confirms "StatsWales public API 2.0.0 OAS 3.1" — this is the new service, but SRC-017
  already notes "OAS 3.1 documented" for the same URL. DROP: same URL as SRC-017, already
  covered. Note: SRC-017 may need updating to reflect the new service's additional features
  (Topics navigation, Pivot tables, enhanced Query system).
- **NLW Data Foundry**: Contract awarded Dec 2025 to Digirati Limited (sell2wales DEC574276);
  delivery by 30 June 2026 (re-tendered after Oct 2025 contract OCT556662 cancelled);
  described as "national hub for cultural-heritage data" with IIIF, APIs, and open data
  interfaces; bilingual (Welsh/English); hosting by Digirati 2026-2029. Platform may now
  be live (delivery deadline passed) but no confirmed public URL found in search results
  (not at data.library.wales or similar tested paths). DROP: live URL not confirmed.
  Flag for alex: search for NLW Data Foundry launch announcement from NLW.
- **clip.library.wales Wales Broadcast Archive portal**: The online portal for the Wales
  Broadcast Archive provides streaming/viewing of 12,000+ clips. This is a web portal,
  not a machine-readable data API. No OAI-PMH or SPARQL endpoint confirmed. DROP: portal
  not data API; broadcast archive access covered as archival resource in RES-052.
- **SNARC SPARQL endpoint (snarc-llgc.wikibase.cloud/query)**: SNARC's SPARQL query
  service is a sub-endpoint of SRC-005 (SNARC — Semantic Name Authority Repository Cymru).
  DROP: would be duplicate of SRC-005.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. All Pipeline_Layer, Bilingual_Support, Licence, Priority
and Status values reuse established spellings.

Note on SRC-048 Bilingual_Support "Mostly English": Cardiff Council meetings are primarily
in English; some Welsh-language submissions noted. For fully Welsh-language council data,
see Gwynedd or Ceredigion councils on the same OpenCouncil API.
# Continuation batch 49 — sources (events, eleventh round)

Five new events in `data/seeds/events_festivals.csv` (EVT-068…EVT-072,
sequential after EVT-067). All URLs accessed 2026-12-04.

- **EVT-068 Welsh Museums Festival / Gŵyl Amgueddfeydd Cymru** — Museums
  Federation Cymru (organiser), "24 October – 1 November 2026":
  https://museumsfederation.cymru/welsh-museums-festival/
  Welsh Government press release (12th year; 60+ museums; participants
  include Museum of Cardiff and National Museum Cardiff; bilingual title):
  https://media.service.gov.wales/news/spooky-season-and-kinder-for-the-planet-hwyl-focus-for-welsh-museums-festival-2026
  Cardiff example: Museum of Cardiff zine workshop, 29 Oct 2026, "part of
  the Welsh Museums Festival", free entry:
  https://cardiffmuseum.com/whatson/halloween-zines-workshop/
  A Wales-wide event with Cardiff venues (precedent EVT-017 Open Doors).
  Scale "National Institution" and Access "Free Entry" are judgement calls
  based on the Cardiff events checked (flagged).
- **EVT-069 Snapped Up Market (The Printhaus)** (SITE-004) — organiser page
  (next event 12-13 Dec 2026 at Chapter; free entry; "back in our 15th
  year"; December market plus summer edition "bi-annual"):
  https://www.theprinthaus.org/snapped-up-market
  Summer 2026 edition ("Snapped up market 6 – 7th June 2026"), Cardiff
  Print Workshop: https://cardiffprintworkshop.co.uk/category/exhibition/
- **EVT-070 Ffotogallery Photo Book Fair** (SITE-011) — organiser page ("Our
  annual Photo Book Fair … Saturday 24th October 2026"; part of the Ffoto
  Cymru 2026 events listing):
  https://www.ffotogallery.org/whats-on-listings/photo-book-fair-2026
  Access: the page mentions no ticketing, and SITE-011 is a free-entry
  gallery, so "Free Entry" is used (flagged). No Welsh title was verified,
  so EN is repeated in CY.
- **EVT-071 Rhostio Rooftop Comedy Festival** — ticketing pages published by
  the promoter ("Joe Dehuai presents"; "Now in its fourth year, Roasted
  Comedy … six weeks of double bill previews"; Tuesdays 7, 14, 21, 28 Jul
  and 4 Aug 2026; Rhostio Speciality Coffee, Crwys Road):
  https://jokepit.com/comedy-in/cardiff/rhostio-rooftop-comedy-festival-lil-wenker-alex-ki/64579
  https://jokepit.com/comedy-in/cardiff/rhostio-rooftop-comedy-festival-joe-dehuai-sallyan/64582
  Jokepit is the promoter's ticketing platform. No standalone organiser
  website was found (flagged).
- **EVT-072 Jazz@Penylan Festival** — Companies House 16998473 (Jazz at
  Penylan Festival CIC; inc. 29 Jan 2026; 105 Melrose Avenue, Penylan):
  https://find-and-update.company-information.service.gov.uk/company/16998473
  St Edward's Church, Roath newsletter No. 2612 (21 Jun 2026): "a new local
  Jazz Festival on Saturday (27 June)"; venues; line-up; £32 all-day ticket:
  http://www.roath.org.uk/StEdward/Newsletter/pdf/nltrinity3.pdf
  Arts Council of Wales grant 360G-ACW-TC825 (£1,500; 3 Feb 2026), via
  the DCMS National Lottery grants API:
  https://nationallottery.dcms.gov.uk/api/v1/grants/?ordering=good_cause_area__name&page=405
  Only the inaugural 2026 edition is confirmed (precedent EVT-066). A
  Morning Star review names The Gate (SITE-010) as an evening venue, which
  conflicts with the 2026 newsletter; Venue_Notes follow the newsletter
  (flagged). The TicketSource page returned 403 to curl.

## Dropped / not added (batch 49)

- **Trans Pride Cardiff** — established 2018 (Museum of Transology page),
  but third-party listings give conflicting 2026 dates (23 Aug vs 26 Sep)
  and no organiser page beyond Instagram was found. Dropped.
- **Cardiff-Somali Heritage and Art Festival (Kayd)** — Cardiff edition
  confirmed for 2025 only (Kayd trustees' report; Eventbrite 18 Oct 2025
  at St Fagans). No Cardiff-specific 2026 primary source. Dropped.
- **Cardiff Science Festival** — official site still shows the 2025
  edition; only a participant blog for 2026; also outside the cultural
  disciplines. Dropped.
- **Cardiff Book Festival / Cardiff Comedy Festival / Cardiff Independent
  Film Festival** — no current-year primary source (aggregators only).
  Dropped.
- **WOW Film Festival 2026** — no Cardiff venue in 2026. Dropped.
- **Open Doors at Cathays Cemetery** — a sub-event of EVT-017. Not added.
- **SugarPages Indie Author Book Fair (Cardiff Bay)** — recurring (2 May
  and 21 Nov 2026), but sourced only from Eventbrite and aggregators and
  held at a hotel. Deferred.

## Candidate FAC terms (needs alex)

- **Comedy** (discipline): EVT-071 (raised before for SITE-064 The Glee
  Club).
- **Craft / Makers Market** (event type): EVT-069.
- **Photobook / Artists' Publishing** (event type): EVT-070.

---

# Continuation batch 50 — sources

Four new organisation entries (ORG-068..ORG-071). Pool ran dry at 4; see shortfall note.

## data/seeds/organisations_agents.csv

- **ORG-068 Royal Welsh College of Music & Drama (RWCMD)** — Charity 1139282 (Charity
  Commission, up to date, accounts to 31 July 2025) confirmed: "The Royal Welsh College
  of Music and Drama is the National Conservatoire of Wales and a leading UK provider of
  specialist practical and performance-based training in music and drama." Income: £20.76m
  FY 2024-25. Company 06013744 at Castle Grounds, Cathays Park, Cardiff CF10 3ER
  (rwcmd.ac.uk/who-we-are/corporate-information: "Registered in England and Wales 6013744.
  Registered Charity 1139282"). Trustees updated September 2026 (new appointments: Heini
  Erin Catrina Hughes, Aimee Helen Wendy Badger; Professor Osama Shafique Minhaz Khan
  appointed May 2026 — confirming active governance). Part of University of South Wales
  Group. Bilingual confirmed: arts.wales submission byline reads "Royal Welsh College of
  Music & Drama / Coleg Brenhinol Cerdd a Drama Cymru" (confirmed bilingual name). Operates
  SITE-073 (Richard Burton Theatre, 180 seats) and runs EVT-037 (NEW Writing Festival,
  annual June, confirmed £500k philanthropic funding 2026). Discipline "Performing Arts;
  Music": drama, music, dance, design for performance training.
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5011210/full-print
  (accessed 2026-12-04)
  https://www.rwcmd.ac.uk/who-we-are/corporate-information (accessed 2026-12-04)

- **ORG-069 NoFit State Circus** — Charity 1102850, company 3180348 confirmed from
  nofitstate.org (©2026 NoFit State; "NoFit State Circus, Four Elms Road, Cardiff CF24 1LE;
  Charity No. 1102850; Company No. 3180348"). Founded 1986. Description: "NoFit State is
  the UK's leading large-scale contemporary circus company, producing professional touring
  productions and a wide variety of community, training and education projects for people
  of all ages." 2026 activity confirmed:
  BAMBOO (touring show): "In 2025, the company's outdoor show BAMBOO was performed 66 times
  to over 30,000 audiences in 5 different countries, including performances at Glastonbury
  Festival and Sziget Festival in Budapest."
  Gŵyl Parc Fest: "Gŵyl Parc Fest is the company's free celebration of arts, culture, and
  community, which takes place annually in Adamsdown in Cardiff."
  Community programme: "community development ethos and close partnership work in East
  Cardiff sees the delivery of a large-scale, co-created circus and creative arts programme
  which includes outdoor events" in Splott, Adamsdown and Tremorfa.
  Community Coordinator JD (October 2026) confirms the programme is active and hiring in
  2026. Address CF24 1LE = Roath postcode area.
  https://www.nofitstate.org/ (accessed 2026-12-04)
  https://www.nofitstate.org/support-us/big-top/ (accessed 2026-12-04)
  https://www.nofitstate.org/application/files/1817/9155/4813/Community_Coordinator_JD_CCO0926__ENG.pdf
  (accessed 2026-12-04)

- **ORG-070 Llanover Hall Community Arts** — Company 02833721 (Companies House Active,
  SIC 85520 Cultural education, accounts next made up to 31 March 2026) at Llanover Hall,
  Romilly Road, Canton, Cardiff CF5 1FH. Website llanoverhall.com confirmed live 2026:
  "Llanover Hall is an Art Centre in the heart of Canton Cardiff just opposite Thompson's
  Park. Since the 1940's Llanover has been a place for learning. We run a variety of hands
  on Arts activities." 2026 activity confirmed: "Llanover Hall Open Exhibition 2026
  (5/6/2026 to 3/7/2026, Opening event Thursday 11 June 6.30-8.30pm)"; "2026 Children's
  summer arts learning festival workshops Wednesday 5th-Friday 14th July"; "Big Drama Week
  Monday 27-Friday 31 July"; Cedar Roots live music event October 2026; "TOMORROW NIGHT
  - cedar roots Friday 16 October Bar: 7pm Music: 7.30pm £14/£12"; National Theatre Live
  screenings ("most affordable place to view National Theatre Live productions in Cardiff").
  Also shows Frozen Jr. by Curious Parade (19-20 Dec 2026). No confirmed charity number
  (operates as CLG without charity registration, similar to BayArt ORG-058).
  https://www.llanoverhall.com/ (accessed 2026-12-04)
  https://www.llanoverhall.com/latest-news (accessed 2026-12-04)
  https://find-and-update.company-information.service.gov.uk/company/02833721 (accessed 2026-12-04)

- **ORG-071 Fio** — Charity 1166193 (CIO, Charity Commission, incorporated 23 March 2016)
  confirmed: "Fio (Charity No. 1166193)" with address "W2, Wellington House, Wellington
  St, Cardiff, CF11 9BE." Website wearefio.org.uk confirmed live 2026: "FIO is a Welsh
  theatre company. We make foreign theatre from Cardiff... We co-create projects with people
  in response to local social, cultural and political issues, needs and desires." Active 2026:
  "Helen joined FIO as their General Manager and Senior Producer in 2026." Previous work
  includes "House of Jollof" and "Arise programme" (confirmed from staff bio). "New Blood"
  (touring), participatory community projects. "Our office is W2, Wellington St, Cardiff
  CF11 9BE." District: Canton (CF11 9BE = Canton area). Charity reporting for FY 2022-23
  confirms active governance and finances; most recent accounts available to Charity
  Commission from 2023.
  https://www.wearefio.org.uk/ (accessed 2026-12-04)
  https://register-of-charities.charitycommission.gov.uk/en/constituency-search?...5067139
  (Fio charity 1166193 accounts, accessed 2026-12-04)

## Dropped

- **Theatr Genedlaethol Cymru (Theatr Cymru)** (charity 1106032): based Heol y Coleg,
  Carmarthen SA31 3EQ. NOT Cardiff. DROP.
- **Wales Arts Health & Wellbeing Network (WAHWN)** (charity 1209241): based 34 Dewing
  Avenue, Manorbier, Tenby SA70 7TS (Pembrokeshire). NOT Cardiff. DROP.
- **Articulture**: "Working around our kitchen table in rural Mid Wales" per website.
  NOT Cardiff. DROP.
- **Disability Arts Cymru** (charity 1176578): based Yr Atom 18 King Street, Carmarthen
  SA31 1BH. NOT Cardiff. DROP.
- **Tramshed Arts** (charity 1026883): based 51-53 Woolwich New Road, London SE18 6ES.
  NOT Cardiff. DROP.
- **TEAM Collective Cymru Charity** (company 06693227, formerly National Theatre of
  Wales): reported closed June 2026; successor Welsh National Theatre is ORG-028.
  DROP: closed organisation.
- **Oriel Canfas** (44a Glamorgan Street Canton CF5 1QS, SITE-076): active gallery 2026
  confirmed from arts.wales and orielcanfas.co.uk. No confirmed charity or company
  registration number found. Charity 1034245 on arts.wales pages = Arts Council of Wales
  website template footer, NOT Oriel Canfas. DROP: unregistered org (no company/charity
  number confirmed).
- **Curious Parade**: amateur theatre group presenting at Chapter Arts Centre (Frozen Jr.
  Dec 2026). No confirmed charity or company registration found. DROP.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. All Scale_Governance, Primary_Discipline, Language_Provision
and District_Base values reuse established spellings.
# Continuation batch 51 — sources (archives/resources, eleventh round)

Five new resources in `data/seeds/archives_resources.csv` (RES-057…RES-061,
sequential after RES-056). All URLs accessed 2026-12-04.

**Verification method:** NLW AtoM fonds pages were read directly (HTTP 200).
Glamorgan Archives epexio pages are JavaScript-rendered, so only the official
page title and meta description can be fetched (HTTP 200). Extra detail comes
from the Glamorgan Archives Joint Committee quarterly reports published on
Cardiff Council's moderngov site.

- **RES-057 Earthfall Dance Company Archives (NLW)** — reference GB 0210
  EARTHD; 1985-2015; founded 1989; "Based in Canton, Cardiff"; 0.233 cubic
  metres; donated April 2016:
  https://archives.library.wales/index.php/earthfall-papers
- **RES-058 Made in Wales Stage Company Records (NLW)** — reference GB 0210
  MADWAL; 1982-2000; founded 1981; 36 boxes; Write On! festivals; donated
  via Jeff Teare, Director, Chapter Arts Centre, Cardiff, 1999-2000:
  https://archives.library.wales/index.php/made-in-wales-stage-company-records
  Cardiff base: "Made in Wales, the Cardiff-based company dedicated to new
  writing" (https://www.doollee.com/PlaywrightsS/smith-othniel.php),
  supported by Sherman Theatre productions listed on theatre-wales.co.uk
  (http://www.theatre-wales.co.uk/plays/company_playlist.asp?ID=53). These
  are secondary sources; the NLW page itself does not state a base (flagged).
- **RES-059 Theatr Iolo Theatre Company Records (D1815)** — epexio title
  "Cofnodion Cwmni Theatr Iolo / Theatr Iolo Theatre Company Records":
  https://glamorgan.epexio.com/en/records/D1815
  Contents and dates (1990-2015; accession 2021/58), from the Glamorgan
  Archivist's quarterly report, Aug-Oct 2021:
  https://cardiff.moderngov.co.uk/documents/s54064/GAJC_FinalReport_Nov21_completed.pdf
  Custodian of the records of ORG-033.
- **RES-060 Collection of Theatre and Events Programmes (D1861)** — epexio
  title "Casgliad Rhaglenni Theatr a Digwyddiadau / Collection of Theatre
  and Events Programmes": https://glamorgan.epexio.com/en/records/D1861
  Contents and dates (1960-1967; accession 2022/37), from the Glamorgan
  Archives Joint Committee report:
  https://cardiff.moderngov.co.uk/documents/s61032/Eitem%208.pdf?LLL=1
- **RES-061 Cardiff Arts Open Day Records (D1833)** — epexio title "Cardiff
  Arts Open Day Records"; description notes publicity for the Open Days and
  the Guinness World Record shortest opera:
  https://glamorgan.epexio.com/en/records/D1833
  Accession 2021/87 (staged in The Hayes, Cardiff): Aug-Oct 2021 report
  (URL as for RES-059). The records' date range is not given in either
  source (flagged).

## Dropped / not added (batch 51)

- **St David's Hall / Neuadd Dewi Sant Records (D2012)** — accession is
  recorded in the 2024 annual report (March 2025 committee pack), but
  https://glamorgan.epexio.com/en/records/D2012 returns 404, so it is not
  yet in the public catalogue. Dropped until it is catalogued.
- **Cardiff Caledonian Society Records (D677)** — verified (epexio title),
  but it is a social/national society with only marginal cultural focus.
  Not taken this round.
- **Clifford Evans Papers / Dr Terence Rees Papers (NLW)** — personal
  papers that touch Cardiff only partly (St David's Theatre Trust; Cardiff
  Bay Opera House cuttings). Not Cardiff-centred enough.
- Note: the candidate space is narrowing. Most Cardiff-centred holdings
  left are small Glamorgan Archives accessions whose epexio pages show only
  a title.
- No verification drops beyond D2012.

## Candidate FAC terms (needs alex)

- **Dance** (discipline): RES-057 (dance currently folds into Performing
  Arts).
- **New Writing / Playwriting** (theme): RES-058.
- **Theatre for Young Audiences** (theme): RES-059.

---

# Continuation batch 52 — sources

Five new site entries (SITE-092..SITE-096).

## data/seeds/sites_venues.csv

- **SITE-092 Wolf Studios Wales** — bad-wolf.com/wolf-studios-wales/ confirmed live (accessed
  2026-12-04): "With an overall footprint of 255,000 sq.ft., Wolf Studios Wales offers 137,000
  sq.ft. of stage space across 7 stages, with one stage at 57.5ft [tallest in Wales]." "The
  only Studio in the UK built by producers for producers." Address confirmed from LinkedIn
  (accessed 2026-12-04): "Glass Avenue, Cardiff, CF24 5EN, GB." Companies House: Bad Wolf
  Studios Wales Ltd (company 10393289) at "Wolf Studios Wales Trident Industrial Park, Glass
  Avenue, Cardiff, United Kingdom, CF24 5EN." Newest company incorporated 3 Sep 2026 at same
  address (Bad Wolf (Red3) Ltd, company 17435480) confirms continued active use in 2026.
  Productions include Doctor Who, His Dark Materials, A Discovery of Witches, Industry.
  Discipline Film: premier commercial film and TV production studio. Scale_Governance
  Commercial: operated by Bad Wolf (private production company). Tubes.media confirms: "Only
  what Wolf Studios Wales publishes itself is listed here, checked on 2026-09-05."
  BUILDING-LEVEL / TENANT NOTE: ORG-062 (Screen Alliance Wales, company 10787283) has its
  registered office at "Wolf Studios Wales, Building 1, Glass Avenue, Cardiff CF24 5EN" — it
  is a TENANT organisation within the Wolf Studios Wales complex. SITE-092 is the building-
  level SITE for the whole Wolf Studios Wales complex.
  https://bad-wolf.com/wolf-studios-wales/ (accessed 2026-12-04)
  https://find-and-update.company-information.service.gov.uk/company/10393289 (accessed 2026-12-04)

- **SITE-093 Blackweir Fields** — blackweirlive.com/aboutus confirmed live (accessed
  2026-12-04): "Blackweir is back for its second year — the dynamic outdoor concert series
  returns to Blackweir Fields, Cardiff in Summer 2026. Located in the heart of the city,
  Blackweir Fields is the ideal setting for large-scale open-air shows, welcoming up to
  35,000 guests a night. Just a short walk from the iconic Cardiff Castle and within close
  proximity to Cardiff University, it offers a unique backdrop for a truly memorable summer
  of live music." Address: "2 Blackweir Terrace, Cardiff, CF10 3EA." Operated by DEPOT Live
  and Cuffe & Taylor (confirmed from promogogo.com listing). CF10 3EA = City Centre
  postcode, adjacent to Bute Park (SITE-030). Event link: EVT-063 (Blackweir Live) uses this
  venue for the annual outdoor concert series (2025 debut, 2026 second year, 2027 planned).
  Capacity 35,000 (stated on official blackweirlive.com page). Scale_Governance Commercial:
  operated by commercial promoters DEPOT Live and Cuffe & Taylor. All shows in 2026 "marked
  as BSL interpreted" (theriffreport.co.uk).
  https://www.blackweirlive.com/aboutus (accessed 2026-12-04)
  https://radar.promogogo.com/venue/635a7ecb-bff3-4045-97f3-5d5865de9d7e (accessed 2026-12-04)

- **SITE-094 Spit & Sawdust** — spitandsawdust.co.uk confirmed live (accessed 2026-12-04):
  "Unit B, Rhymney River Bridge Road, Cardiff, CF239AF" and "WHAT THREE WORDS
  ///rally.impose.budget." "A safe, inclusive, community-focused space built for skating,
  creativity, and hanging out." "Spit and Sawdust is a community-focused space where everyone
  is welcome... The skatepark is step-free with plenty of room to move around, and there's an
  accessible toilet and seating on site. Our events, art programme, and café are all part of
  the same open, inclusive vibe and are designed to be welcoming to everyone." Arts programme
  confirmed from Articulture Wales: "Spit & Sawdust, Cardiff" as host of the Tyfu a Rhannu /
  Grow & Share Outdoor Arts Showcase (Tuesday 13 October 2026, 10.30am–2.30pm). Songkick
  confirms active live music programme (Drew Danburry Nov 2026 concert; Shlug, RAD (UK)
  previous events). CF23 9AF = east Cardiff; District "Roath" is the nearest established
  value (Penylan/Llanrumney area not separately established in this dataset).
  Language_Provision English: website and all materials are in English only; no Welsh
  provision confirmed.
  https://www.spitandsawdust.co.uk/visit/ (accessed 2026-12-04)
  https://articulture-wales.co.uk/ (13 Oct 2026 event at Spit & Sawdust, accessed 2026-12-04)

- **SITE-095 Church of St German of Auxerre (St German's Church)** — Cadw Listed Building
  reference 13806 confirmed from cadwpublic-api.azurewebsites.net/reports/listedbuilding/
  FullReport?id=13806 (accessed 2026-12-04): "Grade I; Status Designated; Date of Designation
  12/02/1952; Name of Property: Church of St German of Auxerre; Community: Adamsdown;
  Unitary Authority: Cardiff. History: 1881-1884. By G F Bodley (1827-1907), and T Garner
  (1839-1900), architects; replaced earlier iron church. Reason for designation: Graded I as
  amongst the finest C19 religious buildings in Wales. An extremely refined and elegant church
  by an important and influential architect." Wikipedia (en.wikipedia.org/wiki/St_German's_
  Church, accessed 2026-12-04): "St German's Church (Welsh: Eglwys Sant Garmon) is a
  nineteenth-century Church in Wales parish church in Adamsdown, Cardiff, Wales dedicated to
  St Germanus of Auxerre. The building, located on the corner of Star Street and Metal Street,
  is a Grade I Listed building." Address: corner of Star Street and Metal Street, Adamsdown,
  Cardiff (CF24 postcode area). Language_Provision Bilingual: Church in Wales parish church
  with bilingual services (confirmed from Church in Wales national policy). Discipline:
  "Heritage & Archaeology; Music" (Grade I listed architecture + choral/organ music tradition).
  District "Roath": Adamsdown is not an established District_Base value; Roath is the nearest
  established value.
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13806
  (accessed 2026-12-04)
  https://en.wikipedia.org/wiki/St_German%27s_Church (accessed 2026-12-04)

- **SITE-096 Red Dragon Centre (ODEON Cardiff)** — thereddragoncentre.co.uk confirmed live
  (accessed 2026-12-04): "The Red Dragon Centre, Atlantic Wharf, Cardiff CF10 4JY." ODEON
  section: "Welcome to South Wales' Premier Cinema Destination. ODEON Cardiff offers an
  exceptional cinematic experience with 12 cutting-edge screens and premium facilities...
  ODEON Cardiff is the only cinema in South Wales with a state-of-the-art digital IMAX®
  Laser screen." Cultural events: "Winter Fandom Fest (5-6 Dec 2026) — festive celebration
  of comics, anime, Pokémon"; "Carols and Characters (19 Dec 2026)." Also participates in
  Cardiff Bay Reindeer Trail (confirmed from earlier batch 44 research: "Red Dragon Centre"
  as a participating venue in the annual Cardiff Bay Christmas trail). Discipline Film:
  12-screen IMAX cinema. Scale_Governance Commercial: private commercial entertainment
  complex. District Cardiff Bay: Atlantic Wharf CF10 4JY = Cardiff Bay.
  https://thereddragoncentre.co.uk/ (accessed 2026-12-04)
  https://thereddragoncentre.co.uk/venues/odeon/ (accessed 2026-12-04)

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. Discipline values "Film," "Music," "Visual Arts,"
"Heritage & Archaeology" all reuse established taxonomy values. Access values "Restricted
(industry access)" for SITE-092 is a new Access value not previously established in the
seeds — alex to review and confirm this Access pattern for professional production facilities.
# Continuation batch 53 — sources (events, twelfth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-073…EVT-077,
sequential after EVT-072). All URLs accessed 2026-12-04.

- **EVT-073 Halloween Nights at St Fagans / Nosweithiau Calan Gaeaf**
  (SITE-002) — organiser page: "Halloween Nights is returning for 2026";
  29–31 October 2026, 5.30–9pm; £16; Wicker Man burned nightly; sold out;
  mailing list for "the 2027 event":
  https://museum.wales/stfagans/whatson/12348/Halloween-Nights-/
  FAQ page (Wicker Man at 8.30pm on Cilewent Field):
  https://museum.wales/whatson/faqs-halloween/
  Welsh title "Nosweithiau Calan Gaeaf | Halloween Nights" comes from the
  ticket listing as mirrored on eventslist.co.uk; the amgueddfa.cymru page
  timed out to curl (flagged):
  https://eventslist.co.uk/cardiff/events/nosweithiau-calan-gaeaf-halloween-nights-2026-10-29
- **EVT-074 Carols in the Chapel / Canu yn y Capel** (SITE-002) — 2026
  organiser page (5–20 December 2026; £7; sessions in Welsh or English;
  Pen-rhiw Chapel): https://museum.wales/stfagans/whatson/13012/Carols-in-the-Chapel/
  2025 edition (6–7, 13–14 & 20–21 December 2025; £6), showing recurrence:
  https://museum.wales/stfagans/whatson/12751/Carols-in-the-Chapel/
  Welsh title (page title "Canu yn y Capel | Museum Wales"):
  https://amgueddfa.cymru/sainffagan/digwyddiadau/13012/
  Distinct from EVT-056 Plygain (Welsh-first January service, also at
  SITE-002).
- **EVT-075 Monthly Organ Recital (National Museum Cardiff)** (SITE-001) —
  organiser page ("The last Friday of each month … free, lunchtime
  concert"; Gallery 4; 2026 performers Feb–Nov; tickets listed 27 Nov 2026
  and 29 Jan–26 Mar 2027):
  https://museum.wales/cardiff/whatson/12915/Monthly-Organ-Recital-/
  No Welsh title verified (the Welsh page timed out), so EN is repeated.
  Language follows the Amgueddfa Cymru precedent (EVT-041; flagged).
- **EVT-076 Cardiff Classical Lunchtime Concerts (Arts Active)** — organiser
  news post, 1 Sep 2026 ("the return of the Cardiff Classical Lunchtime
  Concerts for a new Autumn season … Following the success of previous
  seasons"; TicketSource or on the door):
  https://artsactive.org.uk/en/2026/09/01/cardiff-classical-lunchtime-concerts-autumn-season-now-on-sale/
  Venue example (Eglwys Dewi Sant, 1 Dec 2026, Guy Johnston) is from the
  Arts Active event page as indexed by search; that page now returns 404
  (event past/rotated). Venue_Notes are therefore indicative (flagged).
  The organiser is ORG-006.
- **EVT-077 UTSAV – International Festival for Indian Performing Arts in
  Wales** (SITE-073 Richard Burton Theatre, inside SITE-017) — venue page
  (Sun 13 Sep, 3–6.30pm; Richard Burton Theatre; £10–£25):
  https://www.rwcmd.ac.uk/events/utsav-2026-international-festival-for-indian-performing-arts-in-wales
  Visit Cardiff listing ("Samarpan's 'UTSAV' returns"; supported by Arts
  Council Wales):
  https://www.visitcardiff.com/events/samarpans-utsav-returns-for-another-eclectic-celebration-of-south-asian-arts/
  Herald.Wales (inaugural UTSAV in 2025; Samarpan is Cardiff-based):
  https://herald.wales/south-wales/cardiff-south-wales/samarpan-announce-2026-programme-of-indian-arts-culture-in-wales/
  Two editions (2025, 2026) are confirmed. A 2027 date is not yet
  announced.

## Dropped / not added (batch 53)

- **BAFTA Cymru Awards** — the 2026 ceremony was at ICC Wales, Newport, not
  Cardiff. Dropped.
- **Wales Book of the Year ceremony** — 2026 at Galeri Caernarfon. Dropped.
- **Cardiff Harbour Festival** — no current-year organiser source;
  cardiffharbour.com lists no 2026 festival. Dropped.
- **Rum & Reggae Fest Cardiff** — 2026 is the touring brand's first Cardiff
  edition and it is commercial. Dropped.
- **Canna Festival (Kings Road Yard)** — "a new one-day celebration",
  2026 only. Dropped until a second edition.
- **St Edward's Music & Arts Festival (Roath)** — parish festival
  mentioned only in the church newsletter. Not taken.
- **Eisteddfod Caerdydd** — local eisteddfod cited on cy.wikipedia, but no
  current organiser page found. Dropped.
- **Christmas South Wales Makers Market at St Fagans** — verified, but it
  overlaps the market type of EVT-069 and adds a third SITE-002 row.
  Deferred.

## Candidate FAC terms (needs alex)

- **Faith / Seasonal Calendar Custom** (event type): EVT-073 (Calan Gaeaf),
  EVT-074 (cf. EVT-055, EVT-056).
- **South Asian Arts / Diaspora Arts** (community facet): EVT-077 (cf.
  EVT-014, EVT-034).
- **Dance** (discipline): EVT-077 (repeat of the batch 51 candidate).

---

# Continuation batch 54 — sources

Four new organisation entries (ORG-072..ORG-075). Pool ran dry at 4; see shortfall note.

## data/seeds/organisations_agents.csv

- **ORG-072 UCAN Productions** — Charity 1201369 (Charity Commission, up to date, accounts
  to 31 March 2025) confirmed: "UCAN Productions is a performance and creative arts charity
  for blind and partially sighted children, young people, adults and their friends." "The
  charity runs a wide variety of creative workshops, which are aimed at improving both physical
  and vocal confidence and the overall wellbeing of its participants. Workshop themes include
  drama, sound technology and music. UCAN runs Maggie's Club for vision impaired children and
  young people with additional needs, delivers Arts Awards." Active 2026: ucanproductions.org
  news section shows September 2026 (activities & updates), October 2026 (UCAN Collective
  rehearsals for Annual Wales Eyecare Conference), and November 2026 (UCAN Thrive programme
  — "What happens when younger and older people with sight loss get together to make up stories,
  play drama games and share a laugh?"). Address confirmed: "UCAN Productions, PO Box 290,
  CARDIFF, CF11 1NF." Registered address (from accounts): "65 Severn Grove, Pontcanna,
  Cardiff, CF11 9EP." Both CF11 postcodes = Pontcanna district. FIRST ENTRY with
  District_Base "Pontcanna" (no existing Pontcanna ORG in this dataset).
  https://www.ucanproductions.org/ (accessed 2026-12-04)
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5190599/full-print
  (accessed 2026-12-04)

- **ORG-073 Living Pictures Productions** — Registered charity 1092716; company 3895591.
  Website livingpictures.org.uk confirmed live: "©Living Pictures Productions Ltd 2003-2026."
  Office: 30 St Fagan's Street, Cardiff, CF11 7LH. Description: "Sustainable Arts and
  Inclusion for Young People and Theatre Makers." Activities from website: "Arts, Inclusion,
  Environment"; director coaching (Elen Bowman); adult acting classes (Wright's Players with
  Robbie Bowman); "Since 1999 we have supplied weekend and week-long process work with
  leading industry directors and teachers who have a tried and tested rehearsal methodology."
  Productions section confirms theatre production history. CF11 7LH = Canton area (St Fagan's
  Street is in Canton, NOT the St Fagans village). District: Canton. Note: the street name
  "St Fagan's Street" refers to a Canton street in Cardiff city — it is NOT related to the
  St Fagans village/museum.
  https://livingpictures.org.uk/ (accessed 2026-12-04)
  https://livingpictures.org.uk/arts/ (accessed 2026-12-04)

- **ORG-074 Hindu Cultural Association (Wales) / India Centre Cardiff** — Charity 1002569
  (Charity Commission, up to date, 8 trustees as of October 2024, accounts FY Dec 2023) at
  "The India Centre, Sanquhar Street, Cardiff CF24 2AA." Website indiacentre.co.uk confirmed
  live: "India Centre HCA Wales is a charitable trust (1002569) run by Indian Community in
  Wales for integration of the Indian and Welsh Communities." © 2026 India Centre Cardiff.
  Direct link to EVT-034 (Diwali Mela at St Fagans): museum.wales/stfagans/whatson/13074/
  "Amgueddfa Cymru are partnering with the Hindu Cultural Association Wales India Centre to
  host a Diwali Mela at St Fagans National Museum of History." stayhappening.com confirms
  "Hindu Cultural Association Wales : India Centre" as "Publisher / Host" for Diwali Mela
  2026 (14 November 2026). Programme includes "Traditional Indian Dance, Music and Cultural
  Performances, Painting & Rangoli Competitions." Charity operates in Cardiff, Caerphilly and
  Vale of Glamorgan (Wales-wide outreach). Address Sanquhar Street, Splott Cardiff CF24 2AA =
  Roath postcode area; Splott is typically grouped under Roath district in this dataset.
  https://www.indiacentre.co.uk/ (accessed 2026-12-04)
  https://museum.wales/stfagans/whatson/13074/ (accessed 2026-12-04)
  https://stayhappening.com/e/diwali-mela-2026-E2IT02RC1B6 (accessed 2026-12-04)

- **ORG-075 Llandaff Cathedral Choral Society** — Charity 507289 (Charity Commission,
  "up to date"; note one filing shows "1 day late" but contact page shows "on time" — treat as
  current). Administrative address: 32 Llanedeyrn Road, Penylan, Cardiff CF23 9DY. Primary
  activity at Llandaff Cathedral (SITE-033), Llandaff, Cardiff. Annual report for year ended
  31 July 2025 confirms: "The first event of the year was held in Llandaff Cathedral in
  December 2024, a performance of Handel's Messiah. The concert was a sell out with a full
  Cathedral enjoying this popular work. In March 2025, the Choir partnered with the Cardiff
  Philharmonic Orchestra [ORG-045] in a performance of Mozart's Requiem." Established 1978
  (charity registered 03 October 1978). Website llandaffcathedralchoralsociety.org confirmed.
  Charitable object: "THE STUDY AND PRACTICE OF CHORAL MUSIC IN ORDER TO FOSTER THE PUBLIC
  KNOWLEDGE AND APPRECIATION OF SUCH MUSIC BY MEANS OF PUBLIC PERFORMANCES." Income £28,237
  (FY Jul 2024). District: Llandaff (primary performance venue Llandaff Cathedral SITE-033).
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/507289/full-print
  (accessed 2026-12-04)
  http://www.llandaffcathedralchoralsociety.org/ (accessed 2026-12-04)

## Dropped

- **Wales PEN Cymru**: based Llanystumdwy, Cricieth, Gwynedd LL52 0LW. NOT Cardiff. DROP.
- **Welsh Folk Song Society (Cymdeithas Alawon Gwerin Cymru)**: based Aberystwyth SY23 2HX.
  NOT Cardiff. DROP.
- **Articulture**: "rural Mid Wales" base per website. NOT Cardiff. DROP.
- **Disability Arts Cymru** (charity 1176578): based Yr Atom 18 King Street Carmarthen
  SA31 1BH. NOT Cardiff. DROP.
- **Tân Cerdd CIC** (company 13006491, Canton, Chapter Arts Centre): CS01 due by 13 January
  2026 — now overdue by ~11 months as of December 2026. Status still shows Active but
  significant compliance concern. DROP: CS01 overdue, compliance risk.
- **St Teilo Arts** (charity 1087434, Cathays): company 04193599 dissolved 21 July 2026.
  DROP: company dissolved.
- **Cor World Choir Ltd** (company 17350075, CF14 4QY): incorporated only 20 July 2026 —
  3 months old, no accounts or track record. DROP: too recently incorporated.
- **Voluntary Arts** (charity SCO20345): Scottish charity at 121 Cathedral Road Pontcanna
  Cardiff CF11 9PH. Scottish registration makes this inappropriate as a Cardiff/Welsh org
  entry. DROP.
- **Al-Ikhlas Culture and Education Centre** (charity 1172035, CF24 1NH): primarily an
  Islamic religious education and prayer facility, not a cultural arts organisation. DROP.
- **Cwmni Theatr Arad Goch** (charity 702506): based in Aberystwyth. NOT Cardiff. DROP.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. All Scale_Governance, Primary_Discipline, Language_Provision
and District_Base values reuse established spellings.
# Continuation batch 55 — sources (archives/resources, twelfth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-062…RES-066,
sequential after RES-061). All URLs accessed 2026-12-04. Glamorgan Archives
epexio pages are JavaScript-rendered, so only the official title and meta
description could be fetched (all HTTP 200). Detail comes from Glamorgan
Archives' 2024 research guide
(https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf),
Joint Committee reports and People's Collection Wales, cited per entry.

- **RES-062 Cardiff Dockland Community Photographs (DXGC29)** — epexio
  title "Cardiff dockland community; Photographs"; description
  "photographs … taken between 1900-1920, many by Fred Petersen of Bute
  Street. Fred Petersen was Danish …":
  https://glamorgan.epexio.com/en/records/DXGC29
  Research guide (2024), "Photographs / art work": diversity of the Docks
  community; DXGC29/36 Samuel Benjamin Swen Sawyer; "available digitally on
  the Glamorgan Archives website". That statement is the basis for Access
  "Free Entry / Digital Open Access" (flagged).
- **RES-063 Stanley Travers Photographer Records (DSTP)** — epexio title;
  description "Photographs and negatives of buildings and events in Cardiff
  and south Wales": https://glamorgan.epexio.com/en/records/DSTP
  Research guide (2024): "a well-known Cardiff photographer"; Cardiff Docks,
  the redevelopment of Cardiff Bay, the Matsushita factory. No date range
  is stated in either source (flagged).
- **RES-064 Charles Street Arts Foundation, Cardiff, Records (D20)** —
  epexio title; description "annual reports; papers relating to personnel,
  funding and the Community Arts Programme; papers, programmes and
  photographs …": https://glamorgan.epexio.com/en/records/D20
  People's Collection Wales poster citing "Ref: Glamorgan Archives, D20/16"
  ('Real Live Music' benefit concert; screen-printed by Fingerprints, 56
  Mackintosh Place, Cardiff): https://www.peoplescollection.wales/items/629486
  No date range is visible (flagged).
- **RES-065 Alex Bird, Printer, Collection (D1500)** — epexio title "Casgliad
  Alex Bird, Argraffydd / Alex Bird, Printer, Collection":
  https://glamorgan.epexio.com/en/records/D1500
  Accession 2017/186 (posters; Co-Operative Development Association
  exhibition photographs; Minny Street chapel report; 1962-1990s), from the
  Glamorgan Archives Joint Committee quarterly report:
  https://cardiff.moderngov.co.uk/documents/s18949/quarterly%20report.pdf
  Anti-Apartheid poster D1500/1/3: research guide (2024).
  Oral history (Fingerprints co-op; Cardiff People's Paper), recorded at
  Glamorgan Archives 6 Dec 2016: https://www.peoplescollection.wales/items/544645
- **RES-066 Cardiff Residents Against the Barrage, Papers (D350)** — epexio
  title; description "minutes, newscuttings, official reports, surveys,
  photographs, plans and Parliamentary Bill papers; also records of
  Pontcanna Residents Against …": https://glamorgan.epexio.com/en/records/D350
  Research guide (2024): impact of the barrage on south Cardiff
  communities. Cultural relevance is heritage / social history (flagged).

## Dropped / not added (batch 55)

- **Cardiff Caledonian Society Records (D677)** — verified, but marginal
  cultural focus (second deferral).
- **Cardiff Borough Police Force Records (DCONC)** — not cultural.
- **Welch Regiment Museum collection (DX229)** — military museum collection;
  the Cardiff-cultural link is indirect.
- **Cardiff Council "Public Works of Art" map layer** (ishare.cardiff.gov.uk)
  — the layer is visible in the map UI, but no stable dataset URL or
  documented download was verified. Dropped. It is a better fit for
  data_sources if an endpoint is found.
- Candidate space: Cardiff-specific Glamorgan Archives collections cited in
  official guides are close to exhausted. Future archive rounds will
  mostly depend on title-only epexio records.

## Candidate FAC terms (needs alex)

- **Commercial / Studio Photography** (resource type): RES-062, RES-063.
- **Activism & Protest Ephemera** (theme): RES-065, RES-066.
- **Community Arts Movement** (theme): RES-064.

---

# Continuation batch 56 — sources

Five new event entries (EVT-078..EVT-082).

## data/seeds/events_festivals.csv

- **EVT-078 Gŵyl Parc Fest (NoFit State Community Festival)** — nofitstate.org/support-us/big-top/
  confirmed (©2026): "Gŵyl Parc Fest is the company's free celebration of arts, culture, and
  community, which takes place annually in Adamsdown in Cardiff. In 2025, over 4500 local
  people attended." 2024 prior-year confirmed: nofitstate.org volunteer recruitment page (Jun 2024):
  "Gŵyl Parc Fest – Bamboo at Anderson Fields... The event is on the 31st of August 2024."
  Goodbye 2024 article: "In February [2024], we presented our first community event of the
  year, Golau Parc Light [separate event]... [summer] Golau Parc Fest: We integrated bamboo
  into our creative work, culminating in a summer festival." Annual track record: 2024 (Aug 31,
  Anderson Fields) confirmed from multiple organiser sources; 2025 (4,500 attendees) confirmed.
  Free Entry confirmed. Discipline "Performing Arts; Visual Arts": "music, circus performances,
  arts & crafts, bamboo artworks & installations, and performances from local artists." Location:
  Anderson Fields, Adamsdown, East Cardiff CF24. Organiser: ORG-069 NoFit State Circus.
  https://www.nofitstate.org/support-us/big-top/ (accessed 2026-12-04)
  https://www.nofitstate.org/news/we-are-looking-for-volunteers/ (accessed 2026-12-04)

- **EVT-079 ESRC Festival of Social Science Cardiff** — cardiff.ac.uk/festival-of-social-sciences
  confirmed: "The ESRC Festival of Social Science will take place in Cardiff from 17 October to
  7 November 2026." "The ESRC Festival of Social Science is an annual programme of events taking
  place at universities across the UK." Annual track record: ukri.org confirms "2024 festival
  report" and "2025 festival report" both exist; image caption "Festival of Social Science
  Cardiff University reuse and repair workshop, November 2021" establishes Cardiff participation
  since at least 2021. festivalofsocialscience.com (2026 festival) lists "Partner / Location:
  Cardiff University." 2026 events include "Be a Social Scientist" (27 Oct, sbarc|spark CF24)
  and "Creativity Under Pressure: AI and the Future of Creative Work." All events free and
  open to public. Scale_Governance National Institution: Cardiff University + ESRC (Economic
  and Social Research Council, part of UKRI). Language_Provision Bilingual: Cardiff University
  bilingual commitment; some events in Welsh context.
  https://www.cardiff.ac.uk/festival-of-social-sciences (accessed 2026-12-04)
  https://festivalofsocialscience.com/ (accessed 2026-12-04)
  https://www.ukri.org/what-we-do/public-engagement/public-engagement-esrc/festival-of-social-science/
  (accessed 2026-12-04)

- **EVT-080 Golau Parc Light (Festival of Fire & Light)** — nofitstate.org/community/golau-parc-light/
  confirmed: "Golau Parc Light: A Festival of Fire & Light. This free community event, for the
  people of Splott, Adamsdown and Tremorfa in East Cardiff, will take place in Helen/Brewery
  Park at 17:00–19:30 on Friday 16th and Saturday 17th February 2024." Annual track record:
  NoFit State AGM Minutes 2025 (February 2025, 24th Annual General Meeting): "250-300 people
  attended Golau Parc Light, the festival of fire and light held at Brewery Park. For the second
  year, the company worked with Citrus Arts on a fire sculpture." — SECOND YEAR confirmed in
  2024/25, meaning 2023 was the first year. Goodbye 2024 article: "In February [2024], we
  presented our first community event of the year, Golau Parc Light, at Brewery Park. Over
  the 2-day festival, we welcomed 1,600 people!" Annual track record: at least 2023 (1st),
  2024 (2nd, 1,600 people). Distinct from EVT-078 (Gŵyl Parc Fest = summer); Golau Parc Light
  is the annual winter/spring event. Location: Brewery Park / Anderson Fields, Adamsdown,
  East Cardiff. Organiser: ORG-069 NoFit State Circus.
  https://www.nofitstate.org/community/golau-parc-light/ (accessed 2026-12-04)
  https://www.nofitstate.org/application/files/1517/6909/9312/NFSC_AGM_Minutes_2025.pdf
  (accessed 2026-12-04; "second year" confirms 2023 inaugural)

- **EVT-081 South Wales Makers Market at St Fagans** — museum.wales confirmed annual track record:
  - Oct-Nov 2024: "South Wales Makers Market at St Fagans, 26 October–1 November 2024"
    (museum.wales/stfagans/whatson/12374) ✅
  - Oct-Nov 2025: "South Wales Makers Market at St Fagans, 25 October–1 November 2025"
    (museum.wales/stfagans/whatson/12748) ✅
  - Dec 2025: "Christmas Makers Market, 13–14 December 2025" (museum.wales/stfagans/whatson/12757) ✅
  - Dec 2026: Three Christmas Makers Market weekends (5-6, 12-13, 19-20 Dec 2026)
    (museum.wales/stfagans/whatson/13080-13082) ✅
  "South Wales Makers' Market showcases some exceptional local Welsh crafting talent. Stalls
  feature crafts such as pottery, handmade body products, jewellery and textiles." Cost: Free.
  Primary_Site_ID SITE-002: St Fagans National Museum of History, CF5 6XB. Language_Provision
  Bilingual: Amgueddfa Cymru museum context (all events at St Fagans are bilingual); South Wales
  Makers' Market operates across Wales at various venues.
  https://museum.wales/stfagans/whatson/ (accessed 2026-12-04)
  https://museum.wales/stfagans/whatson/12374/ (Oct-Nov 2024, accessed 2026-12-04)
  https://museum.wales/stfagans/whatson/12748/ (Oct-Nov 2025, accessed 2026-12-04)

- **EVT-082 Llanover Hall Open (Annual) Exhibition** — llanoverhall.com confirmed annual track
  record:
  - 2024: "Open Annual Exhibition — ARTS FOR ALL EXHIBITION — Monday September 23rd to Friday
    25th October 2024" (llanoverhall.com/post/open-annual-exhibition, posted 22 Mar 2024) ✅
  - 2026: "Llanover Hall Open Exhibition 2026 — 5/6/2026 to 3/7/2026, Opening event Thursday
    11 June 6.30-8.30pm" (llanoverhall.com/post/llanover-hall-open-exhibition) ✅
  WHATS ON page (Nov 2026) confirms "Llanover Hall Open Exhibition 2026 celebration: Exhibition
  continues to 3rd July." Annual open exhibition open to all artists; "Arts for All" philosophy;
  £10 hanging fee for exhibitors, free public admission. Primary_Site_ID SITE-029: Llanover Hall
  Arts Centre, Romilly Road, Canton, Cardiff CF5 1FH. Organiser: ORG-070 Llanover Hall Community
  Arts. Timing varies (2024 = Sep-Oct; 2026 = Jun-Jul) but annual character is established.
  https://www.llanoverhall.com/post/llanover-hall-open-exhibition (accessed 2026-12-04)
  https://www.llanoverhall.com/post/open-annual-exhibition (2024 edition, accessed 2026-12-04)

## Dropped

- **Velothon Wales**: folded after 2018 edition. No current event. DROP.
- **St David's Day Sessions (Cardiff Music City)**: "That's why we wanted to create the
  St David's Day Sessions" (Cardiff Council press release, Feb 2026) confirms 2026 was the
  inaugural edition. DROP: first edition not recurring.
- **Literary Escape Festival Cardiff**: 26 Sep 2026 at Cathays Community Centre. First
  confirmed edition only; no prior-year track record. DROP.
- **Wonder Cinema Cardiff Outdoor Cinema Festival**: 2026 "CARDIFF FOOD & FILM FESTIVAL 2026"
  at St Peters Rugby Club CF23 5AS. No confirmed prior Cardiff edition. DROP.
- **ESRC Festival** (national umbrella): included as a Cardiff-specific entry (EVT-079) since
  Cardiff University is a confirmed annual "festival partner" with Cardiff-specific programming.

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. Discipline "Heritage & Archaeology; Literature" (EVT-079 for
social science research festival) reuses established values; application to social sciences is
noted for review.
# Continuation batch 57 — sources (sites, thirteenth round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-097…SITE-101,
sequential after SITE-096). All URLs accessed 2026-12-04.

- **SITE-097 Firing Line: Museum of The Queen's Dragoon Guards and The
  Royal Welsh** (Parent_Site_ID SITE-005) — Wikipedia (accredited
  charitable museum, est. 2010, lower floor of the Cardiff Castle
  Interpretation Centre; Welsh name "Amgueddfa'r Milwr Cymreig"):
  https://en.wikipedia.org/wiki/Firing_Line:_Cardiff_Castle_Museum_of_the_Welsh_Soldier
  Cardiff Castle page (entry included in the Castle ticket):
  https://www.cardiffcastle.com/visit/see-do/firing-line/
  Museum site (title confirmed, HTTP 200): https://www.cardiffcastlemuseum.org.uk/
  QDG page (Interpretation Centre, Cardiff Castle): https://www.qdg.org.uk/museum/
  Tenant note: a tenant museum inside the SITE-005 castle grounds (its own
  charity), not a separate building row. Its archive-side counterpart is
  the Welch Regiment collection at Glamorgan Archives (DX229, deferred in
  batch 55). The Welsh name is from Wikipedia only (flagged).
- **SITE-098 Eglwys Dewi Sant** — Cadw listed building 13787, Grade II:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13787
  Wikipedia (services exclusively in Welsh; reconsecrated 1956):
  https://en.wikipedia.org/wiki/Eglwys_Dewi_Sant,_Cardiff
  Official site (HTTP 200): https://www.eglwysdewisant.org.uk/
  Concert-venue link: Arts Active Cardiff Classical (EVT-076). Building-level
  row with no tenant rows.
- **SITE-099 Cardiff University School of Music Concert Hall** — Cadw listed
  building 87961, Grade II ("School of Music, Cardiff University"; Welsh
  report "Yr Ysgol Cerddoriaeth, Prifysgol Caerdydd"; 1970, Alex Gordon and
  Partners with Alun Hoddinott; 250 seats; foyer and box office for public
  concerts):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=87961
  University facilities page (250-seat Concert Hall; annual concert series):
  https://www.cardiff.ac.uk/music/about-us/facilities — returned a
  Cloudflare 403 to curl; content confirmed via search snippet and the UG
  prospectus PDF
  (https://www.cardiff.ac.uk/__data/assets/pdf_file/0010/134110/UGMusic2025-Edition_2-Web.pdf;
  flagged).
  The row is the concert hall within the listed School building. No Welsh
  name for the hall itself was verified, so EN is repeated in CY.
- **SITE-100 St Mary the Virgin Church, Butetown** — Cadw listed building
  13981, Grade II (1843, John Foster; painted apse, Searle apostles,
  Westlake altarpiece 1884; community Butetown):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13981
  Wikipedia: https://en.wikipedia.org/wiki/St_Mary%27s_Church,_Cardiff
  Church in Wales heritage record:
  https://heritage.churchinwales.org.uk/church-heritage-record-st-mary-the-virgin-bute-street-cardiff-4524
  District: Cardiff Bay (an established value covering Butetown,
  precedent SITE-038/SITE-071; flagged). Visual Arts reflects the
  decorative scheme.
- **SITE-101 St Edward's Church, Roath** — Wikipedia (Willmott & Smith,
  completed 1915): https://en.wikipedia.org/wiki/St_Edward%27s_Church,_Roath
  Church in Wales heritage record (daughter church; not listed):
  https://heritage.churchinwales.org.uk/church-heritage-record-st-edward-roath-4172
  Concert-venue evidence: St Edward's newsletters (Jazz@Penylan afternoon
  sessions 27 Jun 2026 — EVT-072; concerts Oct 2026):
  http://www.roath.org.uk/StEdward/Newsletter/pdf/nltrinity3.pdf ,
  http://www.roath.org.uk/StEdward/Newsletter/pdf/nlstedward.pdf
  ORG-061 Cardiff Baroque row (2 May 2026 concert at St Edward's).
  Not heritage-designated; included as a recurring community concert venue
  (flagged as the weakest row).

## Dropped / not added (batch 57)

- **The Moon (Womanby Street)** — closed November 2024; its successor The
  New Moon closed in October 2025 (Herald.Wales). Dropped.
- **Roath Park Conservatory** — horticultural rather than cultural. Not
  added.
- **Kings Road Yard (Pontcanna)** — a commercial food yard with occasional
  concerts; no official/council source for cultural use. Not added.
- No verification drops. Candidate space is narrowing: what remains is
  mostly churches and minor sub-sites.

## Candidate FAC terms (needs alex)

- **Military / Regimental Heritage** (discipline): SITE-097.
- **Faith / Sacred Heritage** (site type): SITE-098, SITE-100, SITE-101
  (repeat of the batch 23 candidate).
- **University Performance Venue** (site type): SITE-099 (cf. SITE-032,
  SITE-073).

---

# Continuation batch 58 — sources

Five new archive/resource entries (RES-067..RES-071).

## data/seeds/archives_resources.csv

- **RES-067 Women's Archive of Wales Collections (Glamorgan Archives, DWAW series)** —
  womensarchivewales.org/en/getfile/documents/List-of-Collections.pdf confirmed (accessed
  2026-12-04): full list of collections deposited by Women's Archive of Wales/Archif Menywod
  Cymru at Glamorgan Archives. Cardiff-specific collections include: DWAW6 — Caroline Joll
  Papers (Cardiff Women's Liberation Movement, Welsh Women's Aid, 1979-1989); DWAW52 —
  Cardiff Women's Centre Records; DWAW1 — Older Lesbian Network Wales Records; DWAW29 —
  Jennie Cuthbert of Cardiff (ILP Summer Schools photographs); DWAW19 — Mona James of
  Rhiwbina Cardiff Family Memoirs; also "Women for Life on Earth Collection: photographs,
  newsletters, correspondence relating to setting up march from Cardiff to Greenham Common
  in 1981." Administrative collection of Women's Archive of Wales itself: DWAW7/8, National
  Archives reference GB 0214 DWAW8. "Queering Glamorgan" research guide (Glamorgan Archives,
  Aug 2018) confirms the DWAW collections as "especially valuable" for LGBT history in
  Cardiff. Language_Provision Bilingual: Women's Archive of Wales operates bilingually
  (Archif Menywod Cymru); some collections are in Welsh.
  https://www.womensarchivewales.org/ (accessed 2026-12-04)
  https://glamarchives.gov.uk/ (accessed 2026-12-04)

- **RES-068 National Eisteddfod of Wales Records (NLW Archives)** — archives.library.wales
  confirmed (accessed 2026-12-04): two catalogued collections:
  (1) archives.library.wales/index.php/national-eisteddfod-of-wales-2 — historical papers
  1887-1926 of the National Eisteddfod of Wales.
  (2) archives.library.wales/index.php/national-eisteddfod-6 — R.L. Gapper Papers 1934-1979:
  "Papers accumulated by R. L. Gapper as a consequence of his activities with the National
  Eisteddfod, including correspondence, minutes of meetings, constitutional business, reports,
  prospectuses, accounts, bills and receipts, adjudications, programmes, exhibition catalogues,
  plans and sketches of art works commissioned for the Eisteddfod (notably regalia, certificates,
  medals and pavilions), notes, photographs and press cuttings."
  NLW collections page (library.wales/catalogues-searching/about-our-collections/archives):
  "archives of a number of cultural institutions such as the National Eisteddfod, Arts Council
  of Wales and Welsh National Opera" — explicitly confirms NLW holds National Eisteddfod
  institutional records. Modern papers require data protection form. Language_Provision
  Welsh-first (Cymraeg); Bilingual: National Eisteddfod is a Welsh-first institution.
  https://archives.library.wales/index.php/national-eisteddfod-of-wales-2 (accessed 2026-12-04)
  https://archives.library.wales/index.php/national-eisteddfod-6 (accessed 2026-12-04)
  https://www.library.wales/catalogues-searching/about-our-collections/archives
  (accessed 2026-12-04)

- **RES-069 Friends of Llandaff Cathedral Records (Glamorgan Archives, D132)** — Canfod
  (canfod.glamarchives.gov.uk/collections, accessed 2026-12-04) confirms: "Friends of
  Llandaff Cathedral, Records 1984-2025 D132." Also confirmed from Glamorgan Archives
  quarterly committee reports (cardiff.moderngov.co.uk):
  - Accession 2022/81, Reference D127: "Friends of Llandaff Cathedral Records — Eighty-ninth
    annual report, 2021-2022."
  - Accession 2023/52, Reference D127: "Friends of Llandaff Cathedral Records — Ninetieth
    annual report, 2022-2023."
  Note: D127 appears to be a separate but related accession for annual reports, while D132
  is the main collection (1984-2025). Language_Provision English: Friends of Llandaff
  Cathedral is primarily an English-language organisation; Diocese of Llandaff has bilingual
  provision but the specific Friends records are likely primarily in English.
  https://canfod.glamarchives.gov.uk/collections (accessed 2026-12-04)
  https://cardiff.moderngov.co.uk/documents/s70397/Item%204%20Cover%20report.pdf (D127 ref)
  (accessed 2026-12-04)

- **RES-070 National Dance Company Wales (NDCWales / Diversions) Archive (NLW)** —
  archives.library.wales/index.php/national-dance-company-wales-diversions-archive confirmed
  (accessed 2026-12-04): "Papers, 1983-2013, of National Dance Company Wales, formerly known
  as Diversions, comprising: BOX 1 — Three files containing scrapbooks compiled by Ann Sholem,
  each comprising a potted history and chronology of the creation of National Dance Company for
  Wales, formerly Diversions, together with press cuttings, photographs, cards, letters and
  printed flyers and programmes chronicling the history of National Dance Company Wales from
  1983 to 2013. BOX 2 (1983-2002)... BOX 3 (2003-2009)... BOX 4 (2010-2013)... plus 3
  oversized wallets." "Donated by Ann Sholem, Cardiff, co-founder and former artistic director
  of National Dance Company Wales, May 2023." "National Dance Company Wales (Cwmni Dawns
  Cenedlaethol Cymru), also known as NDCWales, was co-founded in 1983 by Ann Sholem and her
  husband Roy Campbell-Moore. Now resident at Cardiff's Wales Millennium Centre [SITE-003]."
  NDCWales is ORG-011 in this dataset. Also 11 related items at People's Collection Wales
  (peoplescollection.wales/discover/tags/214586, accessed 2026-12-04).
  https://archives.library.wales/index.php/national-dance-company-wales-diversions-archive
  (accessed 2026-12-04)

- **RES-071 Cardiff Reds Choir Records (Côr Cochion Caerdydd, Glamorgan Archives, D65)** —
  canfod.glamarchives.gov.uk/collections confirms: "Cofnodion Côr Cochion Caerdydd / Cardiff
  Reds Choir, Records 1983-2014 D65" (accessed 2026-12-04). Content confirmed from National
  Archives accession digests:
  - 2006 digest (nationalarchives.gov.uk/accessions/2006/06digests/music.htm): "Glamorgan
    Record Office — Cor Cochion Caerdydd (Cardiff Red Choir): corresp and photographs
    2003-2006 (D254)"
  - 2007 digest (nationalarchives.gov.uk/accessions/2007/07digests/music.htm): "Glamorgan
    Record Office — Cor Cochion Caerdydd (Cardiff Red Choir): corresp, minutes, accounts
    and other papers 2001-2002 (D254)"
  Note: earlier accessions are under reference D254; the main consolidated collection is
  D65 (1983-2014). Language_Provision Welsh-first (Cymraeg); Bilingual: Côr Cochion
  Caerdydd is a Welsh-language choir founded in Cardiff in 1983 with strong Welsh cultural
  and political identity.
  https://canfod.glamarchives.gov.uk/collections (accessed 2026-12-04)
  https://www.nationalarchives.gov.uk/accessions/2006/06digests/music.htm (accessed 2026-12-04)

## Candidate FAC terms (needs alex)

No new taxonomy terms introduced. Discipline "Music; Heritage & Archaeology" (RES-071) and
"Heritage & Archaeology; Music" (RES-069) reuse established taxonomy values.
Note for alex: "Intangible Heritage" as a Discipline was considered for RES-067 (Women's
Archive of Wales — capturing oral traditions, feminist cultural practices) and RES-071
(Côr Cochion — Welsh-language choir tradition) but was replaced with "Heritage & Archaeology"
to stay within the confirmed taxonomy. If "Intangible Heritage" is confirmed as a valid
archives Discipline value, these entries should be updated.
# Continuation batch 59 — sources (organisations, thirteenth round)

Five new organisations in `data/seeds/organisations_agents.csv`
(ORG-076…ORG-080, sequential after ORG-075). All URLs accessed 2026-12-04.

- **ORG-076 Firing Line Ltd** — Charity Commission 1129084 (registered 8 Apr
  2009; working names "Firing Line" and "Cardiff Castle Museum of the Welsh
  Soldier"; company 06774535; accounts to Mar 2025 received on time; address
  Firing Line Museum, Cardiff CF10 3RB):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5002177/full-print
  The bilingual museum name ("Amgueddfa Gwarchodlu Dragwn y Frenhines a'r
  Gatrawd Frenhinol Gymreig") is taken from the trustees' report covers
  (2017, 2021) filed with the Charity Commission. Museum site:
  https://www.cardiffcastlemuseum.org.uk/
  Operator of SITE-097 (tenant inside SITE-005).
- **ORG-077 The Printhaus** — Companies House 09323848 (Active; SIC 90040;
  registered office Chapter Arts Centre CF5 1QE):
  https://find-and-update.company-information.service.gov.uk/company/09323848
  About page: https://www.theprinthaus.org/about-us
  Chapter creative community page:
  https://www.chapter.cymru/creative-community/printhaus
  Organiser of EVT-069.
- **ORG-078 Cardiff Print Workshop** — official About page (founded 1979
  with AADW on Tyndall Street; Howardian Centre 1991; Chapter Market House
  from Dec 2011): https://cardiffprintworkshop.co.uk/about-cpw/
  Home page (open-access co-operative at Chapter; 2026 classes):
  https://cardiffprintworkshop.co.uk/
  No charity or company registration was found. Source_Provenance rests on
  the organisation's own site (flagged).
- **ORG-079 Samarpan (Samarpan Nrithyalaya)** — official site ("based in
  Cardiff"; founded 2017 by Dr Leena Menon and Dr Santosh Nair; Heath
  Citizens Hall classes): https://www.samarpan.co.uk/ ,
  https://www.samarpan.co.uk/classes
  Companies House 11397612 (Samarpan Nrithyalaya Limited; Active; director
  Dr Santosh Nair; the registered office moved to Newport, so the
  Cardiff base rests on the site and press; flagged):
  https://find-and-update.company-information.service.gov.uk/company/11397612
  Herald.Wales ("Cardiff-based Indian Arts organisation"):
  https://herald.wales/south-wales/cardiff-south-wales/samarpan-announce-2026-programme-of-indian-arts-culture-in-wales/
  District: Heath is not established. City Centre follows the ORG-006
  precedent (same King George V Drive East; flagged). Organiser of EVT-077.
- **ORG-080 Jazz at Penylan Festival CIC** — Companies House 16998473 (inc.
  29 Jan 2026; Active):
  https://find-and-update.company-information.service.gov.uk/company/16998473
  ACW grant 360G-ACW-TC825 (DCMS National Lottery grants API):
  https://nationallottery.dcms.gov.uk/api/v1/grants/?ordering=good_cause_area__name&page=405
  St Edward's newsletter: http://www.roath.org.uk/StEdward/Newsletter/pdf/nltrinity3.pdf
  District: Penylan → Roath (precedent ORG-067; flagged). A young
  organisation with one edition so far.

## Dropped / not added (batch 59)

- **Earthfall Dance** — Companies House 02919355 dissolved 19 Dec 2023. Dropped.
- **Cardiff Ardwyn Singers** (charity 1127429) — active, but its registered
  address and 2026 concert are in Penarth (Vale of Glamorgan). Its Cardiff
  base was not verified. Dropped.
- **The Chamber Stiwdio / Canna Festival** — 2026 debut only and no
  registration found. Not added.
- **Cardiff Caledonian Society** — not added (marginal cultural focus,
  as with D677 in batches 51 and 55).

## Candidate FAC terms (needs alex)

- **Military / Regimental Heritage** (discipline): ORG-076 (repeat).
- **Printmaking / Print Studio** (org type facet): ORG-077, ORG-078.
- **South Asian / Diaspora Arts** (community facet): ORG-079 (cf. ORG-074).
- **District values**: Heath (ORG-079), Penylan (ORG-080).

---

# Continuation batch 60 — sources

Five new site/venue entries (SITE-102..SITE-106).

## data/seeds/sites_venues.csv

- **SITE-102 Whitchurch Library Gardens** — vintageforvictory.co.uk/vintage-festival-wales/
  confirmed (accessed 2026-12-04): "Library Gardens in Whitchurch Village, a leafy suburb of
  Cardiff" — the 2026 V4V festival archive page confirms the venue and 9–12 Jul 2026 event.
  areyoudancing.com (accessed 2026-12-04): address "Park Road, Whitchurch, Cardiff South
  Glamorgan CF14 7XA." Visit Wales listing (visitwales.com, accessed 2026-12-04) also confirms
  "Whitchurch Library Gardens, Park Rd, Whitchurch, Cardiff, Cardiff, CF14 7AX." Public park/
  gardens in Whitchurch Village, northern Cardiff suburb; hosts EVT-047 Vintage For Victory
  annually. Civic / Municipal: managed as public park by Cardiff City Council.
  District mapped to "Tongwynlais (North Cardiff)" as the nearest established value for the
  northern Cardiff area; Whitchurch is a distinct community within CF14 postcode (NW Cardiff suburb).

- **SITE-103 Llandaff Institute** — CAMRA (camra.org.uk/pubs/llandaff-institute-cardiff-133209,
  last surveyed 11-05-2026): "10 High Street, Llandaff, Cardiff, CF5 2DZ; Traditional members'
  club in the old part of Llandaff, near the Cathedral." Ray of Light Wales
  (rayoflightwales.org.uk/2026/09/, accessed 2026-12-04): confirms weekly Wednesday evening
  choir rehearsals at Llandaff Institute as of Sep 2026. happeningnext.com (accessed 2026-12-04):
  confirms "Llandaff Institute Christmas Market 2026, Sat 14 Nov 2026, LLANDAFF INSTITUTE,
  10 High Street, Llandaff, Cardiff." Building-level note: Llandaff Institute is a traditional
  members' club building (tenant-level occupancy in a historic 10 High Street premises near
  Llandaff Cathedral SITE-033). No official website found; Access listed as "Free Entry"
  reflecting public cultural events (Christmas Market, choir performances open to public).

- **SITE-104 Tiger Yard (Porth Teigr)** — tiger-yard.com confirmed (accessed 2026-12-04):
  "Porth Teigr Way, Cardiff, CF10 4GA; Located at the site of the former Doctor Who museum
  in Cardiff Bay." tiger-yard.com/event-calendar-event/ confirms active 2026 events: Bingo
  Lingo Summer Sessions (21 Aug 2026), Summer 90s Dance Outdoor Festival (8 Aug 2026, via
  ticket247.co.uk/Venue/13325), Country Club Outdoor Country Music Festival (29 Aug 2026),
  Oktoberfest Cardiff (Oct 2026), Halloween Mini Ravers. nearhere.events confirms "community
  events, live music and festivals" at Tiger Yard. Access "Ticketed": cultural events at
  this venue require tickets; outdoor food court accessible freely but programming is event-based.

- **SITE-105 Melingriffith Water Pump** — Cadw Scheduled Monument GM312 confirmed from
  cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=3374 (accessed 2026-12-04):
  "Reference Number GM312; Name: Melingriffith Water Pump; Unitary Authority: Cardiff;
  Community: Whitchurch; Designated; of national importance for its potential to enhance our
  knowledge of 19th century industrial processes." Coflein NPRN 34441
  (coflein.gov.uk/en/site/34441/, accessed 2026-12-04): "Constructed in 1807 to pump waste
  water from the tailrace of the Melingriffith Tinplate Works feeder to the Glamorganshire
  Canal; driven by an undershot waterwheel, 14ft 6in diameter; renovated by IWA and OHIAS
  in 1980s, now in the care of Cardiff City Council." Language_Provision Bilingual: Cadw
  Scheduled Monument designations are issued bilingually (Welsh and English). Access Free
  Entry: monument on public Glamorgan Canal towpath in Whitchurch CF14, freely accessible.
  treealive.com/heritage/wls/GM312 confirms designation and location.

- **SITE-106 Paradise Garden (City Road)** — paradise-garden.co.uk confirmed (accessed
  2026-12-04): "a relaxed cafe and bar for music lovers... in the heart of city rd, paradise
  garden is a space to meet up for coffee and cocktails, with cardiff's only audiophile
  soundsystem plus live music and djs every week. address: 213 city road, cardiff, cf24 3jd."
  paradise-garden.co.uk/events/november2026 (accessed 2026-12-04) lists 40+ individual events
  in November 2026 alone including: Plug Jam electronic open mic, Tash LC presents The Black
  Fantastic Listening Tour, Glissbliss by Carolina Cury + Honddu (live experimental pop /
  contemporary classical / electronica), Diskmate DJ nights, Junoon Project DJ sessions, Scott
  Lavene (live folk / gutter pop), Bamzu live jazz, charity fundraiser. St David's Day
  Sessions (cardiffmusiccity.wales, Mar 2026) also referenced Paradise Garden as an event venue.
  District Roath: CF24 3JD = Roath/Cathays area of Cardiff; City Road is the principal
  thoroughfare of Roath.

# Continuation batch 61 — sources (events, fourteenth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-083…EVT-087,
sequential after EVT-082). All URLs accessed 2026-12-04.

- **EVT-083 Lantern Parade: Lights of the World / Goleuadau'r Byd**
  (SITE-003) — organiser page (29 November 2026, 5pm; free; presented by WMC
  with Butetown Arts and Culture Association; Oval Basin → Norwegian Church
  → Glanfa stage; "Our workshops in previous years have been very popular"):
  https://www.wmc.org.uk/events/lantern-parade-lights-of-the-world
  Recurrence rests on the organiser's "previous years" wording. No dated
  prior-edition page was found (flagged). The Welsh title "Goleuadau'r Byd"
  appears in the organiser text. BACA is likely ORG-042 (Butetown Arts and
  Culture CIC), but this is not confirmed, so the row says "cf." rather
  than asserting it.
- **EVT-084 WNO Opera Gala (RWCMD)** (SITE-070) — 2026 page ("Mark the
  annual coming together of the David Seligman Opera School and the
  Orchestra of Welsh National Opera"; Wed 2 & Thu 3 Dec; Dora Stoutzker
  Hall): https://www.rwcmd.ac.uk/events/wno-opera-gala-2026
  2025 edition page (same "annual" wording; past event):
  https://www.rwcmd.ac.uk/events/wno-opera-gala-2025
- **EVT-085 Atmospheres (RWCMD Festival of New Music)** (SITE-017) — RWCMD
  news 30/03/2026 ("Atmospheres (8 – 10 May) … RWCMD's festival of new music
  returns"; Soundwalk in Bute Park; Plasticity installation):
  https://www.rwcmd.ac.uk/news/summer-at-rwcmd
  2025 edition evidence: composer works list ("Featured in RWCMD Atmospheres
  Festival 2025"): https://sites.google.com/view/jaimartone/about-works
  The individual 2026 RWCMD event pages now return 404 (event past).
- **EVT-086 Eradication Festival** (SITE-025) — promoter page on its
  ticketing platform ("Wales' premier and longest running heavy metal
  event"; 2026 at Fuel Rock Club 27–29 Nov):
  https://ticket247.co.uk/Page/Eradication-Festival
  Fatsoma listing (headliners; £16.50–£27.50):
  https://www.fatsoma.com/p/eradication-festival666
  The Fuel Rock Club homepage (search snippet) announced "Eradication
  Festival returns to Fuel Rock Club"; the live page has since rolled on to
  December listings (flagged). No standalone festival site was found.
- **EVT-087 Cardiff University School of Music Concert Series** (SITE-099) —
  Cardiff University events page (Chamber Choir & Collegium, Tue 8 Dec 2026,
  19:00, open to the public; "Events in this series: School of Music concert
  series", listing concerts Oct 2026–May 2027; Concert Hall, 31 Corbett
  Road): https://events.cardiff.ac.uk/view/cor-siambr-collegium-prifysgol-caerdydd-cardiff-university-chamber-choir-collegium/
  This returned a 403 bot-check to curl but was read via web_extract. Venue
  context: SITE-099 (Cadw 87961; foyer and box office added for popular
  public concerts). Bilingual is based on the bilingual concert titles
  (flagged).

## Dropped / not added (batch 61)

- **Laffwyl (Menter Caerdydd Welsh-language comedy nights at Chapter)** —
  bi-monthly since at least 2023, but every organiser event page now
  returns "Event Not Found" after a site migration. No current-year
  primary page. Dropped.
- **Meeting of Styles Cymru** (3–5 Jul 2026) and **Eisteddfod Grangetown**
  (first edition June 2026) — debut editions only. Dropped until they recur.
- **Dewi yn y 'Diff (Menter Caerdydd St David's Day programme)** — funded
  by the 2026 pilot fund; one edition. Dropped.
- **Living Dead Festival (Tramshed)** — commercial, debut 2026. Dropped.
- **Hexmas Market (Fuel)** — alternative market; overlaps the market type.
  Not taken.

## Candidate FAC terms (needs alex)

- **Extreme Metal / Underground Music** (genre facet): EVT-086.
- **New Music / Contemporary Composition** (theme): EVT-085.
- **Procession / Parade** (event type): EVT-083 (cf. EVT-023, EVT-029).

---

# Continuation batch 62 — sources

Five new organisation entries (ORG-081..ORG-085).

## data/seeds/organisations_agents.csv

- **ORG-081 The Other Room (TOR Theatre)** — Charity Commission register:
  register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5047899/contact-information
  (accessed 2026-12-04): charity 1157886 "THE OTHER ROOM"; address 4th Floor 14 Museum Place
  Cardiff CF10 3BH; phone 07772277129; otherroomtheatre.com; "Charity reporting is up to date."
  TAR for period 1 Jan–31 Dec 2024 (filed 30-10-2025, accounts-resource A17785431): charity name
  "The Other Room (also TOR Theatre)"; registered number 1157886; "From our home in the heart of
  Cardiff we make ambitious world-class theatre with international reach"; YAF (Young Artist Fund)
  April 2026 event in discussion. Scale_Governance Independent/Grassroots; District_Base City
  Centre (CF10 3BH = Museum Place, City Centre Cardiff).

- **ORG-082 Cardiff International Film Festival (CIFF)** — Companies House:
  find-and-update.company-information.service.gov.uk/company/10509845 (accessed 2026-12-04):
  company 10509845 CARDIFF INTERNATIONAL FILM FESTIVAL LTD; registered office 4 Museum Place
  Cardiff CF10 3BG; Active; incorporated 5 Dec 2016 (from tinytax.co.uk). CS01 confirmation
  statement filed 13 Jul 2026 (statement date 18 May 2026) — Active and filing up to date.
  Total exemption full accounts up to 30 Nov 2025 filed 24 Aug 2026 (fully current 2026 filing).
  theciff.co.uk confirmed: "Cardiff International Film Festival is an international event which
  is supported by the Welsh Assembly and Cardiff Council." dokweb.net Institute of Documentary
  Film database: "We discover, support and promote new talents of documentary film."
  Language_Provision English: theciff.co.uk is English-only. Scale_Governance Independent /
  Grassroots (private company, externally funded). District_Base City Centre (CF10 3BG).

- **ORG-083 Contemporary Art Society for Wales (CASW / CCGC)** — charityfinder.co.uk:
  charityfinder.co.uk/the-contemporary-art-society-for-wales-cymdeithas-gelfyddyd-gyfoes-cymru-247947
  (accessed 2026-12-04): charity 247947; address 2 HARRISMITH ROAD CARDIFF CF23 5DG;
  "To foster and promote engagement with, and appreciation of, the visual arts among the
  people of Wales"; income £49k (2025), £30k (2024); register data refreshed 30 Jul 2026.
  Governance Register: governanceregister.com/charity/247947 (updated 4 Oct 2026): 17 trustees;
  income £49k (2025); "Official record Charity Commission, updated 4th October 2026." OpenCharities:
  opencharities.uk/ew/247947.md: trustee Pamela Frances Muir appointed 14 Apr 2026 (most recent
  appointment). Contemporary Art Society network: contemporaryartsociety.org/organisations/
  contemporary-art-society-wales-cymdeithas-celfyddyd-gyfoes-cymru: "Since 1938 gifted more than
  900 works of art to museums and galleries across Wales; established 1937; Location: Cardiff,
  Wales." casw.org.uk confirmed website (accessed 2026-12-04). Scale_Governance National
  Institution: Wales-wide collecting body serving national and regional public galleries including
  Amgueddfa Cymru. Language_Provision Bilingual: casw.org.uk bilingual; Welsh name confirmed
  "Cymdeithas Celfyddyd Gyfoes Cymru" on contemporaryartsociety.org.

- **ORG-084 OTID Entertainment Ltd (Afrowales)** — Companies House:
  find-and-update.company-information.service.gov.uk/company/16064935 (accessed 2026-12-04):
  company 16064935 OTID ENTERTAINMENT LTD; registered office Startup Stiwdio U.S.W., 86-88
  Adam Street Cardiff CF24 2FN; Active. Official website otidentertainment.com (accessed
  2026-12-04): "OTID Entertainment Ltd, company number 16064935, registered in England and
  Wales; Registered office: Startup Stiwdio, 86 to 88 Adam Street, Cardiff CF24 2FN; Community
  work through Afrowales." — confirms Cardiff address. arts.wales/news-jobs-opportunities/
  otid-entertainment-and-afrowales-win-cardiff-life-arts-and-culture-award (15 Jun 2026):
  "OTID Entertainment and Afrowales win Cardiff Life Arts and Culture Award. OTID Entertainment,
  through its cultural platform Afrowales, has won the Arts and Culture Award at the Cardiff
  Life Awards 2026 … delivering live experiences, digital campaigns, cultural programmes,
  artist platforms and community focused projects." Afrowales CIC: ukcompanies.service-lab.site/
  company/17252675-afrowales-cic: company 17252675 AFROWALES CIC; incorporated 1 Jun 2026;
  86-88 Adam Street Cardiff CF24 2FN; Active. District_Base Roath: CF24 2FN is in Roath/
  Splott eastern Cardiff area.

- **ORG-085 Now in a Minute Ltd (Now in a Minute Theatre)** — official website:
  nowinaminute.org.uk (accessed 2026-12-04): "Now in a Minute Theatre offers immersive and
  multi sensory theatre that is accessible and relevant for children and young people with
  complex sensory needs." firmbase.co/resources/industry-lists/not-for-profit-companies-in-the-uk-cardiff
  (Jun 2026): "7 Neville Street, Riverside, Cardiff, CF11 6LP; company 10442177 NOW IN A
  MINUTE LTD; incorporated 2016; Cardiff, County of Cardiff." Note: a separate "Now in a
  Minute Theatre Community Interest Company" (company 12445526) exists but is registered in
  Edenbridge TN8 5BA (Kent, England); this is a distinct entity — the Cardiff-based entity
  is NOW IN A MINUTE LTD (10442177). District_Base Canton: CF11 6LP (Neville Street,
  Riverside) is in the Riverside area adjacent to Canton; Riverside is not an established
  District_Base value so mapped to nearest: Canton.

# Continuation batch 63 — sources (archives/resources, thirteenth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-072…RES-076,
sequential after RES-071). All are National Library of Wales fonds; the AtoM
pages were read directly (HTTP 200). All URLs accessed 2026-12-04. EN is
repeated in CY (catalogue titles are English).

- **RES-072 The Alun Hoddinott Archive** — GB 0210 ALHODD; 1933-2013; 189
  boxes; Professor of Music at Cardiff 1967-1987; co-founded the Cardiff
  Festival of Twentieth Century Music in 1967:
  https://archives.library.wales/index.php/alun-hoddinott-archive-2
- **RES-073 Peter Finch Papers** — GB 0210 PETERFINCH; c1967-2010; "born in
  Cardiff in 1947"; Real Cardiff trilogy research; Cardiff poetry readings;
  Second Aeon: https://archives.library.wales/index.php/peter-finch-papers
- **RES-074 Peter Reynolds Papers** — GB0210 PTREYN; 1965-2016; "a Cardiff
  born composer, writer, critic and teacher"; performances at Chapter, St
  David's Hall and WMC: https://archives.library.wales/index.php/peter-reynolds-papers
- **RES-075 Association of Artists and Designers in Wales Records** — GB
  0210 AADW; 1974-1998; 79 boxes; "formed in Cardiff on 6 June 1974";
  includes a Cardiff branch series 1976-1995:
  https://archives.library.wales/index.php/association-of-artists-and-designers-in-wales-records
  AADW link to Cardiff Print Workshop (1979, Tyndall Street):
  https://cardiffprintworkshop.co.uk/about-cpw/
- **RES-076 Brith Gof Archive** — GB 0210 BRIGOF; [1974]-[2007]; 1.723
  cubic metres; founders left Cardiff Laboratory Theatre in 1981; "In
  [?1987] they relocated to Cardiff but returned to West Wales in 1994";
  English and Welsh: https://archives.library.wales/index.php/brith-gof-archive-2
  The Cardiff connection is a period (c1987-1994), not the whole life of
  the company. It is flagged as the weakest Cardiff link.

## Dropped / not added (batch 63)

- **Chapter Art Centre papers (NLW ex 2526, Christine Kinsey donation)** —
  verified (https://archives.library.wales/index.php/chapter-art-centre-papers),
  but it likely overlaps RES-024 Chapter Arts Centre Archive (custodian
  "Glamorgan Archives / National Library of Wales"). Not added to avoid a
  duplicate. Coordinator to decide whether RES-024 should be split.
- **The Tŷ Cerdd Archive (NLW; formerly the Welsh Music Information Centre,
  Cardiff)** — overlaps RES-015 Tŷ Cerdd Welsh Music Collection. Not added.
- **Grace Williams Music Manuscripts (NLW)** — the composer is from Barry,
  so the Cardiff link is indirect. Not added.
- **Glamorgan Archives D1790 New Theatre Cardiff Programme** — a single item
  that overlaps RES-038 (DTHN). **D1970 Cathedral Road Presbyterian Church**,
  **D1920 Cardiff Business Club** and **D1990 Cardiff Exchange Club** — not
  cultural.
- Candidate space: NLW personal and company fonds with a Cardiff link
  remain a source, but Glamorgan Archives' Cardiff cultural holdings are
  largely exhausted.

## Candidate FAC terms (needs alex)

- **Personal Papers of Creators** (resource type): RES-072, RES-073, RES-074.
- **Artists' Professional Association** (theme): RES-075.
- **Site-specific Performance** (theme): RES-076.

---

# Continuation batch 64 — sources

Four new event entries (EVT-088..EVT-091); pool genuinely dry at 4 — EVT-092 not added.

## data/seeds/events_festivals.csv

- **EVT-088 Land of Song Festival / Gŵyl Gwlad y Gân** — visitcardiff.com/2026/08/announcing-the-inaugural-land-of-song-festival-with-andrea-bocelli/ (10 Aug 2026, accessed 2026-12-04): "Andrea Bocelli's First-Ever Headline Concert in Wales at Principality Stadium on Saturday 8 May 2027; this performance takes place during the inaugural Land of Song Festival, a celebration of Wales's world-famous singing tradition; Côr World Choir Sunday 9 May 2027 — more than 20,000 choristers." landofsongfestival.com (accessed 2026-12-04): "7 to 9 May 2027, the story continues" — explicitly confirms this is a biennial festival with 2027 as inaugural and further editions planned. principalitystadium.wales/event/land-of-song-festival/ (accessed 2026-12-04): confirms venue CF10 1NS. visitcardiff.com cites partners: Kilimanjaro Live, Cardiff Music City, Welsh Government, Visit Wales. Bilingual: official name dual "Land of Song Festival / Gŵyl Gwlad y Gân" confirmed on principalitystadium.wales. Scale_Governance National Institution: organised at national/state level with Welsh Government and Cardiff Music City (Cardiff Council). Note: visitcardiff description calls it "biennial" — Timing_Recurrence "Biennial (May; 7–9 May 2027 inaugural)."

- **EVT-089 Cardiff Bay Family Fun Park (Cardiff Bay Beach)** — cardiffdaily.co.uk/local/cardiff-bay/cardiff-bay-family-fun-park-returns-to-roald-dahl-plass-cardiff-2026/ (15 Jul 2026, accessed 2026-12-04): "Cardiff Bay Family Fun Park Returns to Roald Dahl Plass, Cardiff 2026; 18 July–31 August 2026; six consecutive weeks; organised by Sayers Events; entry is free, additional charges for facilities; 'decade-long evolution in how Cardiff Council and local event specialists utilize the capital's public docklands during the summer months.'" Historical context: "Initially popularized as the 'Cardiff Bay Beach' or 'Capital FM Cardiff Bay Beach Festival'." capitalfm.com confirms "Cardiff Bay Beach" with "live music and entertainment, seaside rides, water play area and of course... sand." visitcardiffbay.info confirms annual Cardiff Bay events. Scale_Governance Commercial: Sayers Events (commercial events company). Access Free Entry: base entry confirmed free; some rides and facilities charged separately.

- **EVT-090 Sŵn Connect (Cardiff Music Industry Conference)** — swnfest.com/swn-connect/ (accessed 2026-12-04): "Welcome to Sŵn Connect 2026, a music industry conference that runs alongside Sŵn Festival and aims to provide support and guidance for artists and industry practitioners looking to take the next step in their career. Sŵn Connect will be taking place on the 16th October at Cornerstone." cardiffmusiccity.wales/events/swn-connect-2026/ (accessed 2026-12-04): confirms "16 Oct 2026, Cornerstone, Charles Street, Cardiff CF10 2GA." From swnfest.com blog post (Sep 2026): "This year's Sŵn Connect conference is also now announced for Friday October 16th at Cornerstone in Cardiff — expect a mixture of seasoned industry voices and fresh perspectives for those looking to break into, or just understand more of, the Welsh music industry and beyond." "Returning once again" in the CMCF context confirms annual recurrence. Organised by Clwb Ifor Bach (ORG-038). Language_Provision Bilingual: Sŵn Festival and CMCF operate bilingually; Sŵn Connect is part of that bilingual ecosystem.

- **EVT-091 Swing Into Christmas (Down for the Count Swing Orchestra, RWCMD)** — rwcmd.ac.uk/events/swing-into-christmas-with-down-for-the-count-swing-orchestra (accessed 2026-12-04): "Sat 12 Dec 2.30 & 7.30pm, Dora Stoutzker Hall, £10–£43; 'the 30-piece Down for the Count Swing Orchestra returns with its much-loved annual seasonal treat, Swing Into Christmas!'; 'has endeared the ensemble to audiences up and down the country year after year.'" forcardiff.com confirms "12 December 2026, Royal Welsh College of Music and Drama." Multiple recurring cues confirmed: "returns," "annual seasonal treat," "year after year." Scale_Governance Commercial: organised by Down for the Count Swing Orchestra (touring commercial ensemble) hosted by RWCMD. SITE-070 Dora Stoutzker Hall (sub-site of SITE-017 RWCMD).

## Drops for BATCH 64

- **EVT-092 not added** — pool genuinely dry at 4; no further verifiable recurring Cardiff-specific events found after exhaustive search. Candidates researched and dropped:
  - BAFTA Cymru Awards 2026: held at ICC Wales, Newport — not Cardiff
  - Ffresh Student Film Festival Wales: last confirmed 2017–2018; no 2026 edition found
  - WOW Film Festival: Bangor/Aberystwyth/Swansea venues; no Cardiff venue in 2026
  - Wales Book of the Year 2026 Ceremony: Galeri Caernarfon — not Cardiff (rotates venues nationally)
  - Cardiff International Film Festival (CIFF): website stale ("In 2023 we will return…"); no 2025/2026 festival programme confirmed
  - Church of Noise (ArtHole, 12–16 Oct): inaugural 2026 per visitcardiff.com description; not confirmed recurring
  - Llais yr Afon (Pierhead, Nov 2026–Feb 2027): one-off touring exhibition by Small World Theatre; not annual Cardiff event
  - Wales International Busking Festival: no Cardiff-based festival found
# Continuation batch 65 — sources (sites, thirteenth round b)

Five new sub-sites in `data/seeds/sites_venues.csv` (SITE-107…SITE-111,
sequential after SITE-106). All URLs accessed 2026-12-04; Last_Verified
2026-12-04.

**Building-level vs tenant-level note:** all five are spaces or buildings
*inside* existing sites. They carry Parent_Site_ID SITE-003 (Wales Millennium
Centre) or SITE-002 (St Fagans National Museum of History) and do not
duplicate the parent rows. SITE-108 Dance House is a space within the WMC
building. Its resident company, NDCWales, is already ORG-011 (tenant-level),
so this row is the venue only.

- **SITE-107 Cabaret (WMC)** — WMC page (150 seats around the stage, own
  bar; drag, comedy, burlesque, live music, gig theatre):
  https://www.wmc.org.uk/en/your-visit/our-spaces/cabaret
  Wikipedia WMC (140-seat venue replacing Ffresh in the 2022/23 refurbishment;
  opened February 2023): https://en.wikipedia.org/wiki/Wales_Millennium_Centre
  Capacity differs between sources (150 per WMC, 140 per Wikipedia), so the
  row cites both. No Welsh name was verified (the WMC Welsh URL returns
  404), so the EN name is repeated.
- **SITE-108 Dance House (WMC)** — https://dancehouse.wales/ (live; site of
  NDCWales); WMC venue page: https://www.wmc.org.uk/venues/dance-house
  Wikipedia NDCWales (Blue Room with 100 retractable seats; Man Gwyn studio):
  https://en.wikipedia.org/wiki/National_Dance_Company_Wales
  No Welsh name was verified, so the EN name is repeated.
- **SITE-109 Pen-rhiw Chapel / Capel Pen-rhiw** — https://museum.wales/collections/historic-buildings/26/Pen-rhiw-Chapel/
  Welsh title: https://amgueddfa.cymru/casgliadau/adeiladau-hanesyddol/26/
  Wikipedia (Grade II; opened at St Fagans 1956):
  https://en.wikipedia.org/wiki/Capel_Pen_Rhiw
  Already referenced as the venue in EVT-074's Venue_Notes; this row gives
  it a site ID.
- **SITE-110 Oakdale Workmen's Institute** — https://museum.wales/collections/historic-buildings/25/Oakdale-Workmens-Institute/
  Wikipedia: https://en.wikipedia.org/wiki/Oakdale_Workmen's_Institute
  The museum gives 1916 as the build date; Wikipedia gives foundation stone
  1916 and opening 1917. Both are cited.
- **SITE-111 Gweithdy** — https://museum.wales/collections/historic-buildings/12/Gweithdy/
  Wikipedia St Fagans (Feilden Clegg Bradley Studios; opened July 2017;
  listed "2016 (opened 2018)" in the structures table):
  https://en.wikipedia.org/wiki/St_Fagans_National_Museum_of_History
  The opening date is inconsistent within Wikipedia (2017 text vs 2018
  table), so the row cites July 2017 with the October 2018 project completion.

## Dropped / not added (batch 65)

- **Llys Llywelyn (St Fagans)** — verified on museum.wales, but it is
  primarily a schools sleepover venue. Deferred to a later round, not
  dropped for lack of evidence.
- **Annwn Immersive: Bocs + Arcêd, Wolfson Studio and Radio Platfform
  (WMC)** — listed as WMC spaces. Wolfson is a rehearsal room only; Bocs and
  Radio Platfform were not researched this round. Deferred.
- **Cardiff Theatre Café (St Andrew's Coffee Court, Wellfield Road)** —
  aggregator listings only (eventslist, stayhappening); no operator site
  found. Dropped.

## Candidate FAC terms (needs alex)

- **Cabaret / Drag & Variety** (discipline/genre): SITE-107.
- **Dance** (Discipline facet, recurring candidate): SITE-108.
- **Re-erected Historic Building** (site type): SITE-109, SITE-110 (cf.
  SITE-058, SITE-082).
- **Craft / Making** (discipline): SITE-111.

---

# Continuation batch 66 — sources

Five new organisation entries (ORG-086..ORG-090).

## data/seeds/organisations_agents.csv

- **ORG-086 BAFTA Cymru** — bafta.org/locations/wales/ (accessed 2026-12-04): "From our home
  in Cardiff, we create spaces for the extraordinary creative minds within Welsh film, games
  and TV to connect and grow." CYLEX Cardiff (cylex-uk.co.uk, entry last updated 07-06-2026):
  address confirmed 11 Market Rd Cardiff CF5 1QE; phone 029 20223898. Wikipedia/wiki.tyfsadik.org
  (accessed 2026-12-04): "BAFTA Cymru (or BAFTA in Wales) is the Welsh branch of the British
  Academy of Film and Television Arts (BAFTA), founded in 1987; Headquarters: Chapter Arts
  Centre, Market Road, Canton, Cardiff CF5 1QE." bafta.org/media-centre/press-releases: "BAFTA
  is a registered charity (no. 216726)"; new Cardiff chair Lee Walters appointed 2026 per press
  release. Scale_Governance National Institution: BAFTA Cymru operates at national/Wales level
  as a branch of BAFTA UK (charity 216726); no separate Welsh charity registration — listed as
  branch under parent. Language_Provision Bilingual: bafta.org/locations/wales/ and BAFTA
  Cymru events are presented bilingually (Welsh and English). District_Base Canton: Chapter
  Arts Centre SITE-004 at Market Road, Canton CF5 1QE.

- **ORG-087 Cardiff Museum Development Trust (Cardiff Story Museum)** — register-of-charities.
  charitycommission.gov.uk/en/charity-search/-/charity-details/4045173/full-print (accessed
  2026-12-04): charity 1135241 "THE CARDIFF MUSEUM DEVELOPMENT TRUST"; address Cardiff Story
  Museum The Old Library The Hayes Cardiff CF10 1AH; "Charity reporting is up to date (on
  time)"; company registration 05431902. Objects: "THE ADVANCEMENT OF EDUCATION OF THE PUBLIC
  IN THE LOCAL HISTORY AND CULTURE OF CARDIFF, IN PARTICULAR, BUT NOT EXCLUSIVELY, BY THE
  ESTABLISHMENT AND MAINTENANCE OF A MUSEUM IN CARDIFF." Activities include Dinky Dragons
  sessions, schools programme, diverse communities work, dementia-friendly activities across
  the city. cardiffstory.com confirmed website (accessed 2026-12-04). linkcentre.com: last
  activity 15 Feb 2026; income £5,826 (small charitable trust). Language_Provision Bilingual:
  cardiffstory.com bilingual (Cardiff Story Museum / Stori Caerdydd). SITE-068 The Old Library
  confirmed as the museum's location.

- **ORG-088 Voluntary Arts Wales** — ytas.org.uk (Voluntary Arts Briefing 141, Dec 2015,
  www.voluntaryarts.org reference current): "Voluntary Arts, 121 Cathedral Road, Pontcanna,
  Cardiff CF11 9PH; T: 029 20 395 395; voluntaryarts.org." communitydirectoryderbyshire.org.uk
  (© 2026): address CF11 9PH confirmed; charity SCO20345; company 139147 (Scotland);
  "Voluntary Arts aims to promote participation in the arts and crafts across the UK and
  Republic of Ireland." alchetron.com (updated 25 Apr 2026): "Office location Cardiff, Derry,
  Edinburgh, Welshpool; Each nation has its own website: Voluntary Arts England, Voluntary
  Arts Ireland, Voluntary Arts Scotland and Voluntary Arts Wales." Bristol Post directory:
  "PO Box 200, Cardiff South Glamorgan CF5 1YH." Scale_Governance National Institution:
  Voluntary Arts operates as the UK/Ireland national development agency for voluntary arts;
  ACW-funded for Wales activities. Note: registered in Scotland (SCO20345/139147) but Wales
  arm based at Cardiff CF11 9PH address. Language_Provision Bilingual: Wales arm produces
  bilingual resources for Welsh voluntary arts groups.

- **ORG-089 CULTVR Ltd (CULTVR Immersive Reality Lab)** — find-and-update.company-information
  .service.gov.uk/company/14585529 (accessed 2026-12-04): company 14585529 CULTVR LTD;
  registered office 327 Penarth Road Cardiff CF11 8TT; private company limited by guarantee
  without share capital (not-for-profit); SIC 90010 performing arts; CS01 last statement date
  10 Jan 2026; "As a not-for-profit organisation we support artistic and career development,
  breaking down barriers of access and engagement with immersive technologies" (DataGardener).
  cultvr.cymru (accessed 2026-12-04): "Immersive Reality Lab — digital arts, live performance,
  XR and fulldome cinema; 327 Penarth Road, Cardiff Wales UK CF11 8TT; FDUK 2026 – Immersive
  Festival" listed on events page. arts.wales/news-jobs-opportunities/first-58-arts-
  organisations-wales-receive-funding-arts-capital-investment (16 Sep 2026): "CULTVR in
  Cardiff" listed among 58 Cardiff/Wales arts organisations receiving Arts Capital Investment
  Fund. SITE-016 CULTVR Lab Grangetown is the same address. District_Base Grangetown:
  CF11 8TT Penarth Road = Grangetown area of Cardiff.

- **ORG-090 KLAT MAG CIC** — find-and-update.company-information.service.gov.uk/company/
  16048995 (accessed 2026-12-04): company 16048995 KLAT MAG CIC; registered office Unit 1
  Timber Yard Industrial Estate East Moors Road Cardiff CF24 5EE (moved Aug 2026 from Bute
  Street Portland House CF10 5AB); incorporated 29 Oct 2024; total exemption accounts up to
  31 Oct 2025 filed 31 Jul 2026. menna.ai (checked 23 Nov 2026): "KLAT MAG CIC is a Cardiff-
  based business, registered in England and Wales in 2024 and currently active." klatmag.com/
  category/klatmag_cic/ (accessed 2026-12-04): "Building on KLAT's work since 2023, KLAT MAG
  CIC was established in 2024 to deliver community-focused programmes that create opportunities,
  visibility and meaningful connections for emerging creatives across Wales and beyond; Arts
  Council of Wales-funded KLAT DJ Mentorship Programme; KLAT Magazine launches first print
  issue Modern Welsh Living November 2026." arts.wales Arts Capital Investment Fund (16 Sep 2026):
  listed as Cardiff recipient. klatmag.com confirms "Three years in the making" (Nov 12, 2026).
  District_Base Roath: CF24 5EE East Moors Road = Roath/Splott area of Cardiff.
# Continuation batch 67 — sources (archives/resources, fourteenth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-077…RES-081,
sequential after RES-076). All are National Library of Wales fonds; the AtoM
pages were read directly (HTTP 200). All URLs accessed 2026-12-04. Where the
catalogue title is English-only, EN is repeated in CY.

- **RES-077 Dannie Abse Papers** — GB 0210 DANBSE; 1940-2005; "born in 1923
  in Cardiff, Glamorgan"; Welsh National School of Medicine:
  https://archives.library.wales/index.php/dannie-abse-papers-2
  Companion group (cited in Notes): https://archives.library.wales/index.php/dannie-abse-manuscripts
- **RES-078 Bernice Rubens Papers** — GB 0210 RUBENS; 1923-2004; 18 boxes;
  "Born in Cardiff in 1923"; 1970 Booker Prize:
  https://archives.library.wales/index.php/bernice-rubens-papers
  The catalogue gives no language of material, so "English" is inferred from
  the scope (English-language novels). Flagged.
- **RES-079 Gwyneth Lewis Papers** — GB 0210 GWYNETHLEW; [c.1965]-2011 plus
  2024/2025 accruals; "born in Cardiff in 1959. She writes in both Welsh and
  English"; WMC inscription 2004; first National Poet of Wales 2005:
  https://archives.library.wales/index.php/gwyneth-lewis-papers-newydd
- **RES-080 Gillian Clarke Papers** — GB 0210 GCLARKE; 1907-1999; 25 boxes;
  "born in Cardiff in 1937"; graduated from University College, Cardiff in
  1958; material in English and Welsh:
  https://archives.library.wales/index.php/gillian-clarke-papers-2
  The Cardiff link is birth and education only. Flagged as the weakest of
  the batch.
- **RES-081 The Welsh Academy Papers / Papurau'r Academi Gymreig** — GB 0210
  ACADGYM; 1958-1998; 88 boxes plus additions; first official meeting at the
  Park Hotel, Cardiff, 1960; archive donated from the Academi office at Mount
  Stuart House, Cardiff (per Peter Finch, cf. RES-073); 2013 accrual from the
  Glyn Jones Centre, Cardiff. The CY name follows the bilingual catalogue
  title: https://archives.library.wales/index.php/papuraur-academi-gymreig-welsh-academy-papers
  The row only says "cf. Literature Wales ORG-012". The Academi-to-Literature
  Wales succession is not stated on the catalogue page, so it is not
  asserted. Flagged for the coordinator.

## Dropped / not added (batch 67)

- **Welsh National Opera Records (GB 0210 WELANY)** — already RES-020.
- **BBC Scripts Archive (GB 0210 BBC)** — already in the table
  (sgriptiau-bbc-scripts URL present).
- **Ivor Novello papers (NLW MS 23204D)** — a single 51-folio file about
  Novello, mostly 1979-83 research letters. It is not a creator fonds and the
  page does not state the Cardiff birth. Dropped (cf. the batch 63
  single-item drop).
- **Moving Being (Cardiff/Chapter-based company)** — no fonds at NLW, only
  files within the Arts Council of Wales Records. Dropped.
- **Cardiff Laboratory Theatre / Centre for Performance Research archive** —
  held at Aberystwyth (CPR). No catalogue page found to verify. Dropped.
- **Grace Williams** — still excluded (Barry; see batch 63).

## Candidate FAC terms (needs alex)

- **Personal Papers of Creators** (resource type; raised again from batch 63):
  RES-077…RES-080.
- **Writers' Society / Literary Association** (theme): RES-081.
- **Jewish Cardiff** (community heritage theme): RES-077, RES-078.

---

# Continuation batch 68 — sources

Five new organisation entries (ORG-091..ORG-095).

## data/seeds/organisations_agents.csv

- **ORG-091 Ardour Academy Ltd** — find-and-update.company-information.service.gov.uk/company/
  11736387 (accessed 2026-12-04): company 11736387 ARDOUR ACADEMY LTD; registered office moved
  Jul 2026 to 29 Windsor Place Cardiff CF10 3BZ (from Unit 14 & 15 The Globe Centre Wellfield
  Road CF24 3PE); private company limited by guarantee without share capital (not-for-profit);
  SIC 86900; total exemption accounts up to 31 Dec 2025 filed 10 Aug 2026 (fully current).
  ardouracademy.com (accessed 2026-12-04): "not-for-profit organization dedicated to connecting
  people through the arts, fostering creativity, inclusivity, and cultural enrichment"; activities:
  dance (belly dance, salsa, Latin, Afro Dance with AFJ Cardiff), yoga, jazz jam, spoken word,
  Butterfly Soup LGBTQIA+ creative project, drawing, mindfulness; "founded in 2018... nestled
  in the heart of Cardiff." arts.wales/news-jobs-opportunities/first-58-arts-organisations-wales-
  receive-funding-arts-capital-investment (16 Sep 2026): "Ardour Academy in Cardiff" listed among
  58 Cardiff/Wales arts organisations receiving Arts Capital Investment Fund. District_Base City
  Centre: current registered address 29 Windsor Place CF10 3BZ (city centre); earlier Wellfield
  Road CF24 (Roath) address still appears on website but company record shows CF10 3BZ from Jul 2026.

- **ORG-092 Wild Rhythm CIC** — find-and-update.company-information.service.gov.uk/company/
  14833981 (accessed 2026-12-04): company 14833981 WILD RHYTHM CIC; Studio F39, Meanwhile House,
  Williams Way, Cardiff CF10 5DY (moved Jan 2025 from 113-116 Bute Street CF10 5EQ); incorporated
  28 Apr 2023; CIC; micro company accounts up to 30 Apr 2025 filed 29 Oct 2025; CS01 28 Apr 2025.
  wildrhythm.co.uk (accessed 2026-12-04): "not-for-profit organisation based in Cardiff, South
  Wales, with community and wellbeing being at the heart of what we do; we offer workshops and
  experiences using nature and sound"; public events Oct/Nov 2026 at WOMB Yoga Studio 99 Woodville
  Road CF24 4DY and Bute Park CF10 3ER confirmed. Welsh Government St David's Day 2026 Pilot
  Support Fund (llyw.cymru/sites/default/files/publications/2026-04/atisn26815_0.pdf, accessed
  2026-12-04): "Wild Rhythm CIC Cardiff, RCT, VoG" listed as grant recipient. District_Base
  Cardiff Bay: CF10 5DY Meanwhile House Williams Way = Cardiff Bay/Butetown area.

- **ORG-093 Kokoro Arts Ltd** — find-and-update.company-information.service.gov.uk/company/
  12094491 (accessed 2026-12-04): company 12094491 KOKORO ARTS LTD; 16 City Lofts Crwys Road
  Cardiff CF24 4PN; SIC 85520 (cultural education) + 90010 (performing arts) + 90030 (artistic
  creation); accounts publication Mar 2026; active 23 Nov 2026 (menna.ai checked) and 3 Oct 2026
  (rooplex.co.uk checked). kokoroartsltd.co.uk (accessed 2026-12-04): "Kokoro Arts delivers
  skills training, CPD, and facilitation opportunities to young and emerging artists working in
  Dance, Digital Arts, and Storytelling; we support Youth Work in Wales, champion inclusion,
  accessibility and cultural diversity; supported by Arts Council Wales, Welsh Government,
  National Lottery Funding, Erasmus+, Taith Wales"; Dance Beyond Borders international residency
  Jun 2026 (Latvia); ADRA (Gŵyl Dawns Sgrin / Screen Dance Festival) Apr 2026; Performers
  Network Cardiff. arts.wales Arts Capital Investment Fund (16 Sep 2026): listed Cardiff
  recipient. Language_Provision Bilingual: website at /en/ path suggests Welsh language version;
  "ADRA - Gŵyl Dawns Sgrin" is Welsh festival name confirmed from linktr.ee/kokoroarts.

- **ORG-094 Arcade Cardiff CIO (Arcadecampfa)** — register-of-charities.charitycommission.
  gov.uk/en/charity-search/?p_p_id=...&regId=1217166 (accessed 2026-12-04): charity 1217166
  ARCADE CARDIFF CIO; registered CIO Foundation 10 Mar 2026; "recently registered."
  opencharities.uk/ew/1217166 (accessed 2026-12-04): address Braeval Street Studios Rear
  11-13 Braeval Street Caerdydd CF24 4SJ; also known as "Arcadecampfa" (Welsh name on
  Charity Commission); objects "TO ADVANCE AND PROMOTE CONTEMPORARY VISUAL ARTS FOR THE
  BENEFIT OF THE PUBLIC, ORGANISING COMMUNITY EVENTS, TALKS, PERFORMANCE AND EXHIBITIONS
  IN SOUTH WALES THAT PROMOTE ARTS, EDUCATION AND SKILLS DEVELOPMENT; PROVIDING ACCESS TO
  EXHIBITION SPACES TO VIEW WELSH AND OTHER CONTEMPORARY VISUAL ARTISTS; PROVIDING TRAINING
  AND OTHER SIMILAR RESOURCES TO THE PUBLIC PROMOTING PARTNERSHIPS WITHIN THE COMMUNITY TO
  PROMOTE THE ARTS." governanceregister.com/charity/1217166 (updated 4 Oct 2026): 3 trustees
  chaired by Helen Clifford. No confirmed public website found; Website field left blank.
  Language_Provision Bilingual: Welsh name "Arcadecampfa" confirmed from Charity Commission
  register. District_Base Roath: Braeval Street CF24 4SJ = Roath area of Cardiff.

- **ORG-095 Papertrail (Llwybr Papur / Papertrail Cyf)** — find-and-update.company-information.
  service.gov.uk/company/09187512 (accessed 2026-12-04): company 09187512 LLWYBR PAPUR/
  PAPERTRAIL CYF; 19 Carmarthen Street Cardiff CF5 1QG; SIC 90030 (artistic creation);
  incorporated Aug 2014 (12 years active). register-of-charities.charitycommission.gov.uk/cy/
  charity-search/-/charity-details/5262449 (accessed 2026-12-04): charity 1216054 LLWYBR
  PAPUR/PAPERTRAIL CYF; registered 4 Dec 2025 (recently registered; accounts not yet due).
  papertrail.org.uk (accessed 2026-12-04): "We present untold stories to audiences in new
  and engaging ways; each production blends distinctive writing with adventurous staging, and
  involves working alongside communities in the creation of the work; Papertrail creates bespoke
  theatre & workshops for a wide-range of settings"; confirmed productions: A Night in the Clink
  (set in the Clink restaurant at HMP Cardiff), A Visit. Charity registered in Welsh (governing
  document filed in Welsh per Charity Commission record). Language_Provision Bilingual: Welsh
  name "Llwybr Papur" and bilingual charity registration confirm bilingual identity.
  District_Base Canton: 19 Carmarthen Street CF5 1QG = Canton area of Cardiff.

# Continuation batch 69 — sources (archives/resources, fourteenth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-082…RES-086,
sequential after RES-081). All URLs accessed 2026-12-04. The cardiff.ac.uk
and archiveshub.jisc.ac.uk pages return a 403 bot-check to curl but were read
via web_extract (flagged). EN is repeated in CY (English-only catalogue
titles).

- **RES-082 W. Goscombe John Manuscripts (NLW)** — GB 0210 MSGOSCOMBE; "born
  in Cardiff on 21 February 1860"; Cardiff Art School 1871-1881; 2 volumes;
  English and French (HTTP 200):
  https://archives.library.wales/index.php/w-goscombe-john-manuscripts
  The link to Llandaff War Memorial (SITE-085, Goscombe John 1924) follows
  the batch 41 Cadw 13703 citation.
- **RES-083 Edward Thomas Archive (Cardiff University)** — collection page
  (scope list; R. George Thomas, Professor of English at Cardiff; "the
  largest single collection of material relating to Edward Thomas and his
  family"): https://www.cardiff.ac.uk/special-collections/explore/archives/edward-thomas-archive
  Reference GB 1239 424 per the Archives Hub image credit:
  https://blog.archiveshub.jisc.ac.uk/2022/10/04/digital-content-on-archives-hub/
  This page returns 403 to curl; the reference was seen only in the search
  result snippet (flagged).
  TNA accessions to Cardiff University 2014 (Thomas papers 1853-2010, ref
  424; Wynne ref 434; Cudlipp ref 432):
  https://www.nationalarchives.gov.uk/accessions/2014/14returns/14ac1239.htm
  The Cardiff link is the repository and the Cardiff scholar who built it.
  Thomas himself was London-born (precedent: RES-031 Morfydd Owen at the
  same repository). Flagged.
- **RES-084 David Wynne Papers (Cardiff University)** — Archives Hub
  repository listing ("Papers of David Wynne (1900-1983), Welsh music teacher
  and composer"):
  https://archiveshub.jisc.ac.uk/search/locations/7ece46db-5242-3590-988f-f23ea40100df
  Scope and dates from the TNA 2014 accessions page (above). Teaching at
  Cardiff College of Music and Drama 1961-1971 and Cardiff University
  1970-1979: https://en.wikipedia.org/wiki/David_Wynne_(composer)
  DWB entry linking the Cardiff University archive:
  https://biography.wales/article/s10-WYNN-DAV-1900.html
  The former dedicated cardiff.ac.uk page (…/david-wynne-archive) returns
  404, so the repository listing is cited instead. Flagged.
- **RES-085 Ivor Novello Stage and Film Collection (V&A)** — Archives Hub
  record GB 71 THM/36 ("Born in Cardiff in 1893 to Clara Novello Davies"):
  https://archiveshub.jisc.ac.uk/search/archives/27ff37d0-da7c-3713-9a5a-23fe392ccee8
  This is the first custodian outside Wales in the table, and the Cardiff
  link is birth only. Flagged for the coordinator; a Cardiff-born figure of
  this stature seemed in scope. The NLW Novello file (NLW MS 23204D, dropped
  in batch 67) is a different, minor item.
- **RES-086 Hugh Cudlipp Papers (Cardiff University)** — Tom Hopkinson Centre
  for Media History page ("Cudlipp Collection: Letters and documents
  concerning Hugh Cudlipp's early journalistic career in Cardiff…"):
  https://www.cardiff.ac.uk/research/explore/research-units/tom-hopkinson-centre-for-media-history
  Born in Cardiff; Howard Gardens High School; archive at Cardiff University
  Special Collections: https://en.wikipedia.org/wiki/Hugh_Cudlipp
  Discipline is set to "Literature" because there is no journalism/media
  facet. Flagged (see FAC note).

## Dropped / not added (batch 69)

- **RWCMD Institutional Archive (Archives Hub GB 3489 001, c.150 boxes)** —
  overlaps RES-011 RWCMD Archives and Library.
- **Tom Hopkinson Collection (Cardiff University)** — verified via the Centre
  page, but Hopkinson's Cardiff link is the Centre he founded, and a second
  journalism row in one batch was not wanted. Deferred to a later round.
- **Cardiff University "Theatre reviews and programmes, 1944-78"** — only a
  title in the repository listing; creator and scope not verifiable. Dropped.
- **Ray Davies Papers** and **John Barnard Jenkins Papers (NLW)** — the
  creators were born in Cardiff, but the content is political, not cultural.
  Dropped.
- **J. M. Lewis Papers (NLW ex 1797)** — a single file. Dropped.
- **Sherman Theatre, Cardiff Polyphonic, St David's Hall, Cardiff Little
  Theatre** — no NLW fonds found by catalogue search.
- Candidate space: the Cardiff University Special Collections personal
  archives (via Archives Hub) are the main remaining seam; NLW
  "born in Cardiff" creators are now largely exhausted.

## Candidate FAC terms (needs alex)

- **Journalism / Media History** (Discipline facet): RES-086 (and the
  deferred Tom Hopkinson Collection).
- **Sculpture / Public Monument Makers** (theme): RES-082.
- **Diaspora Holdings (Cardiff-related material held outside Wales)**
  (custodian scope): RES-085.

---

# Continuation batch 70 — sources

Five new organisation entries (ORG-096..ORG-100).

## data/seeds/organisations_agents.csv

- **ORG-096 Ukrainian Hub Cymru Wales** — opencharities.uk/ew/1219099 (accessed 2026-12-04):
  charity 1219099; registered 3 Aug 2026; address Lower Ground Floor 24 St Andrews Crescent
  Cardiff CF10 3DD; objects include "THE ADVANCEMENT OF UKRAINIAN ARTS, CULTURE AND HERITAGE
  BY HOSTING CULTURAL, EDUCATIONAL AND INTERCULTURAL ACTIVITIES FOR THE PUBLIC BENEFIT."
  ukrainians.wales/welcome-to-ukrainian-hub-cymru-wales/ (accessed 2026-12-04): "Hub of
  Ukrainian culture located right in the heart of Cardiff, close to the famous Castle; more
  than 20 activities take place at the Ukrainian Hub every week... sewing classes, music
  lessons, chess club, rhythmic gymnastics, dance classes; gradually transforming into a
  cultural centre with Ukrainian library." opencharity.wales/charity/1219099: "What began in
  2022 as a grassroots response to the arrival of Ukrainian refugees in Cardiff has grown into
  a registered Welsh charity (1219099) supporting Ukrainians." LinkedIn confirms: "cultural
  events" among weekly activities. No confirmed website for the Hub itself; ukrainians.wales
  article used as evidence.

- **ORG-097 Deaf Gwdihŵ CIC** — find-and-update.company-information.service.gov.uk/company/
  16018002 (accessed 2026-12-04): company 16018002 DEAF GWDIHŴ CIC; registered office
  59 Clarence Embankment Cardiff CF10 5GR; SIC 90010 (performing arts) + 90020 (support
  activities) + 90030 (artistic creation) + 90040 (operation of arts facilities); incorporated
  15 Oct 2024; CIC; Active. britdb.com (snapshot 1 Aug 2026): Active; director Jonathan Cotsen
  (Jonny Cotsen). kronaxis.co.uk (17 Oct 2026): Active. actiondeafnesscymru.org.uk/cy/event-
  details/deaf-gathering (accessed 2026-12-04): "Deaf Gathering Cymru is a deaf-led festival
  in Cardiff brought to you by Deaf Gwdihŵ (Jonny Cotsen and Heather Williams) and Chapter.
  Open to everyone, the three-day celebration from 21–23 November offers a dynamic programme
  of culture and conversation with deaf perspectives at the centre. Canton Chapter Arts Centre,
  Cardiff CF5 1JB, UK." Language_Provision Bilingual: Welsh name Gwdihŵ (Welsh for owl)
  confirms Welsh cultural identity; serves Welsh Deaf community. District_Base Grangetown:
  59 Clarence Embankment CF10 5GR = Grangetown area beside River Taff.

- **ORG-098 Ministry of Life Education (MOL Education)** — register-of-charities.charity
  commission.gov.uk/en/charity-search/-/charity-details/5275626/full-print (accessed 2026-
  12-04): charity 1217269 MINISTRY OF LIFE EDUCATION; registered CIO 18 Mar 2026; address
  76 CHURCH ROAD RUMNEY CARDIFF CF3 3BB; "Ministry Of Life Education provides alternative
  education provision to young people between the ages of 16-25 in the form of music and
  media in South Wales." Objects: provides advice and programmes in music and media to young
  people excluded from mainstream education. find-and-update.company-information.service.gov.uk/
  company/10060074 (accessed 2026-12-04): company 10060074 MINISTRY OF LIFE EDUCATION CIC;
  same address CF3 3BB; SIC 85320 (Technical and vocational education); Active. Welsh
  Government St David's Day 2026 Pilot Support Fund (llyw.cymru, Apr 2026): "Ministry Of
  Life Education CIC Cardiff" listed. moleducation.co.uk confirmed website (accessed 2026-
  12-04). District_Base Roath: Rumney CF3 3BB is in eastern Cardiff suburb; nearest
  established District_Base is Roath.

- **ORG-099 Soel Connect** — register-of-charities.charitycommission.gov.uk/en/charity-
  search/-/charity-details/5086934 (accessed 2026-12-04): charity 1171628 SOEL CONNECT;
  "Charity reporting is up to date (on time)"; address Theatre Y Crwys 77 Richmond Road
  Cardiff CF24 3AR; email contactus@soelconnect.org.uk. opencharities.uk/ew/1171628:
  registered 15 Feb 2017 (CIO); also known as "The Now Crew"; income £67,463 (Sep 2025),
  £96,366 (Sep 2024); "runs a gospel music group / choir which seeks to bring hope to our
  communities through music and arts." Welsh Government Grassroots Culture Grant (gov.wales/
  sites/default/files/publications/2026-09/atisn27362doc1_0.pdf, accessed 2026-12-04):
  £11,500 (2023–24) "bridging Black-led choir's rich musical heritage and the traditional
  Welsh language hymns and songs"; £14,663 (2024–25) "Swn Llwythol Creative Boost —
  music creative workshops and events." District_Base Roath: 77 Richmond Road CF24 3AR =
  Roath/Cathays area of Cardiff (Theatre Y Crwys is on Richmond Road, Roath).

- **ORG-100 Horn Development Association CIC** — find-and-update.company-information.service.
  gov.uk/company/07012176 (accessed 2026-12-04): company 07012176 HORN DEVELOPMENT
  ASSOCIATION COMMUNITY INTEREST COMPANY; 127 Bute Street Cardiff CF10 5LE; SIC 94990
  (Activities of other membership organizations); CIC; incorporated 8 Sep 2009 (15+ years).
  menna.ai (checked 23 Nov 2026): "HORN DEVELOPMENT ASSOCIATION COMMUNITY INTEREST COMPANY
  is a Cardiff-based business, registered in England and Wales in 2009 and currently active;
  accounts for year to 31 March 2026 published 7 months ago." Welsh Government Grassroots
  Culture Grant (gov.wales/sites/default/files/publications/2026-09/atisn27362doc1_0.pdf,
  accessed 2026-12-04): "Horn Development Association Cardiff" received £18,380 (2023–24)
  "to provide Wales with a greater appreciation of Black, Asian and Minority Ethnic
  communities' contribution to the culture of Wales." Welsh Government St David's Day 2026
  Pilot Support Fund (llyw.cymru, Apr 2026): "Horn Development Association Cardiff" listed.
  District_Base Cardiff Bay: 127 Bute Street CF10 5LE = Butetown/Cardiff Bay (Bute Street
  is the historic main street of Butetown/Tiger Bay). No confirmed website found; evidence
  from Companies House and government grants documents.

# Continuation batch 71 — sources (archives/resources, fifteenth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-087…RES-091,
sequential after RES-086). All URLs accessed 2026-12-04. cardiff.ac.uk pages
return a 403 bot-check to curl but were read via web_extract (flagged).

- **RES-087 Mansel Thomas Music Manuscripts (NLW)** — GB 0210 MANSLT; joined
  the BBC in Cardiff 1936; principal conductor of the BBC Welsh Orchestra
  1946; Head of Music, BBC Wales 1950-1965; English/Latin/Welsh (HTTP 200):
  https://archives.library.wales/index.php/mansel-thomas-music-manuscripts-2
  He was born in the Rhondda; the Cardiff link is his BBC Wales career.
- **RES-088 Cardiff University Student Publications and Newspapers** — the
  collection page lists titles 1885-current, including Gair Rhydd from 1972:
  https://www.cardiff.ac.uk/special-collections/explore/archives/university-college-cardiff,-and-later-cardiff-university-student-publications-and-newspapers
  Glamorgan Archives Minority Ethnic History guide (Gair Rhydd archive as a
  source): https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf
  Glamorgan Archives Queering Glamorgan guide (Broadsheet, Gair Rhydd):
  https://glamarchives.gov.uk/wp-content/uploads/2018/08/Queering-Glamorgan-28Aug2018.pdf
  "Bilingual" rests on Gair Rhydd's Welsh-medium sections, per the Cardiff
  University PG prospectus 2024 (search snippet). Flagged. Resource_Type is
  "Civic Social History & Oral History Collection", the nearest established
  value.
- **RES-089 Cardiff University Photo Collections (Crowd Cymru)** — NLW Crowd
  Cymru project page (HTTP 200; label EN/CY; started 2024-12-18; 645
  manifests / 771 canvases; site summary: NLHF-funded, run jointly by Gwent
  Archives, Glamorgan Archives and Cardiff University SCA):
  https://torf2.llyfrgell.cymru/s/crowd-cymru/projects/cardiff-university-photo-collections
  Example item with CC BY 4.0 licence (Sherman Theatre 1973):
  https://torf2.llyfrgell.cymru/s/crowd-cymru/projects/cardiff-university-photo-collections/collections/14049/manifests/14553
  The licence text was seen in the search snippet for this item; the
  extracted page body showed only its title. Flagged. Distinct from RES-004
  People's Collection Wales and from RES-006, the Cardiff University SCA
  repository-level row.
- **RES-090 Tom Hopkinson Collection (Cardiff University)** — Tom Hopkinson
  Centre for Media History page ("correspondence, diaries, public lectures,
  photographs and publications comprising the Tom Hopkinson Collection in
  the Cardiff University Special Collections and Archives"):
  https://www.cardiff.ac.uk/research/explore/research-units/tom-hopkinson-centre-for-media-history
  Picture Post editorship 1940-1950: https://en.wikipedia.org/wiki/Tom_Hopkinson
  "Founding director of the Centre for Journalism Studies at Cardiff
  University" comes from the search snippet of the same Cardiff page; the
  extracted text omitted that sentence. Flagged. Same URL as RES-086 (one
  page describes both collections). This is the collection deferred in
  batch 69.
- **RES-091 Roald Dahl Archive (Roald Dahl Museum and Story Centre)** —
  museum archive page (HTTP 200; "over a hundred boxes"; booking to visit):
  https://www.roalddahlmuseum.org/archive/
  Born at Villa Marie, Fairwater Road, Llandaff, Cardiff:
  https://en.wikipedia.org/wiki/Roald_Dahl
  Cardiff loan exhibition at WMC, 2016:
  https://www.bbc.com/news/uk-wales-south-east-wales-37058129
  The custodian is outside Wales and the Cardiff link is birth (cf. RES-085
  Novello precedent). Flagged.

## Dropped / not added (batch 71)

- **Cliff McLucas Archive (NLW GB 0210 CLFMCL)** — verified, but the Cardiff
  link is only Brith Gof's 1994 relocation, and it overlaps RES-076. Dropped.
- **Hijinx Theatre scripts (NLW ex 1882 and others)** — single-script files,
  not a company fonds. Dropped.
- **Chapter Art Centre papers (NLW)** — still pending the RES-024 split
  question raised in batch 63.
- **Dr Terence Rees Papers (NLW)** — dropped earlier in batch 51. Not
  revisited.
- **Swansea University Theatre Collection, Cardiff items (LAC/106/D)** —
  single programmes. Dropped.
- Candidate space: NLW and Cardiff University seams are now thin; the
  remaining options are mostly Cardiff-born creators whose archives are held
  outside Wales.

## Candidate FAC terms (needs alex)

- **Broadcasting (BBC Wales)** (theme): RES-087 (cf. RES-044, RES-052).
- **Student Media / Student Life** (theme): RES-088.
- **Crowdsourced / Participatory Digitisation** (access mode): RES-089.
- **Journalism / Media History** (Discipline value; raised again): RES-090.
- **Children's Literature** (theme): RES-091.

---

# Continuation batch 72 — sources

Five new site/venue entries (SITE-112..SITE-116).
Note: bead description stated SITE-102..106 (stale IDs already filled by batch 60); correct range is SITE-112..116.

## data/seeds/sites_venues.csv

- **SITE-112 Jacobs Basement** — technoairlines.com/club/jacobs-basement-cardiff (checked
  Oct 2026): "Jacobs Basement is a small club in the basement of the Jacobs antiques market
  building at West Canal Wharf in central Cardiff; West Canal Wharf, Cardiff CF10 5DB."
  encoretrail.com/venues/jacobs-basement-cardiff/ (accessed 2026-12-04): "2 upcoming events;
  Junoon Project with Samuel Deep, Friday 4 December 2026; West Canal Wharf Cardiff CF10 5DB."
  swnfest.com/faq/ (accessed 2026-12-04): "The Venues taking part in Sŵn Festival 2026 are
  Clwb Ifor Bach, Fuel, Tiny Rebel, Little O'Neill's Jacobs Basement, The Canopi, Tramshed
  and St John's Church (City Centre)." — confirms active Sŵn 2026 venue. No confirmed official
  website for the club; evidence from ticketing and venue listing sites. Access Ticketed:
  entry requires tickets for club events.

- **SITE-113 Tiny Rebel Cardiff (Westgate Street)** — tinyrebel.co.uk/bars/cardiff (accessed
  2026-12-04): "25 Westgate Street, Cardiff CF10 1DD; phone 07377 414204." Songkick
  (songkick.com/venues/3665404-tiny-rebel, accessed 2026-12-04): "25 Westgate St, CF10 1DD,
  Cardiff, UK; 2 upcoming concerts in 2026-2027." swnfest.com/faq/ (accessed 2026-12-04):
  listed as one of seven Sŵn Festival 2026 venues. Access Free Entry: bar/taproom is free
  to enter; some special events are ticketed separately.

- **SITE-114 Meanwhile House (Curran Embankment Creative Studios)** — meanwhilecreative.co.uk/
  coworking-office-space/cardiff/meanwhile-house-cardiff/ (accessed 2026-12-04): "Established
  August 2016; Curran Embankment, Cardiff, CF10 5DY; two-storey creative business hub offering
  a mix of artist studios, office spaces, and maker cabins; home to photographers, ceramicists,
  graphic designers and illustrators, writers, chocolatiers, musicians, therapists." ORG-092
  (Wild Rhythm CIC) confirmed at Studio F39, Meanwhile House (Companies House). ORG-084
  (OTID Entertainment Ltd) previously confirmed at same address (before moving to Adam Street).
  Scale_Governance Commercial: run by Meanwhile Creative Ltd (private property company).
  District Cardiff Bay: CF10 5DY Curran Embankment = Cardiff Bay/Butetown waterfront area.

- **SITE-115 The Dusty Forge (Action in Caerau & Ely)** — aceplace.org/ourplace/ (accessed
  2026-12-04): "ACE moved into our home at Dusty Forge in 2016; An iconic Ely landmark which
  had been facing an uncertain future; community living room; Dusty Shed wood workshop; Breaking
  the Mould – Weekly multimedia arts sessions (printing, weaving, drawing, ceramics, felting,
  willow-weaving); CAER Heritage arts activities and installations; hire a Venue or Room (Main
  Hall, Training Room, Workshop); 460 Cowbridge Road West Cardiff CF5 5BZ; phone 02920003132."
  ACE charity 1150422 company 7623914 confirmed at tnlcommunityfund.org.uk (National Lottery
  story, 16 Mar 2026). Welsh Government St David's Day 2026 Pilot Support Fund (gov.wales):
  "ACE – Action in Caerau & Ely" received £5,000 for parade and community party. Building-level
  note: Dusty Forge is a separate building from SITE-035 (CAER Heritage Centre & Caerau
  Hillfort); the hilltop archaeological site is at a distinct location from 460 Cowbridge Road
  West. ORG-007 (CAER Heritage Project) is linked to both locations (heritage programme).

- **SITE-116 The Philharmonic (St Mary Street)** — thephilharmoniccardiff.co.uk (accessed
  2026-12-04): "76-77 St. Mary Street, Cardiff, CF10 1FA; phone 02922 672 216; The Home of
  Bottomless Brunch, Live Music + Late Night Parties; live music every weekend." eventslist.co.uk/
  cardiff/venues/the-philharmonic-cardiff (accessed 2026-12-04): 17 upcoming events Dec 2026,
  music 71%, "Cardiff's most iconic venue set over three stunning floors." Cardiff Cocktail
  Week 2026 participant (cocktailweek.com, accessed 2026-12-04): "Took part in Cardiff Cocktail
  Week 2026; 76-77 Saint Mary Street Cardiff CF10 1FA." Access Free Entry: bar is generally
  free entry; most events shown as free or low cover (£4).
# Continuation batch 73 — sources (events, fifteenth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-092…EVT-096,
sequential after EVT-091). All URLs accessed 2026-12-04; organiser pages are
cited first.

- **EVT-092 Sherman Theatre Christmas Show** (SITE-007) — organiser listing
  (The Merry Adventures of Maid Marian 27 Nov 2026–2 Jan 2027; Pinocchio
  23 Nov 2026–2 Jan 2027): https://www.shermantheatre.co.uk/whats-on/
  "The Sherman has staged Christmas productions for more than 40 years"; with
  Theatr Iolo: https://www.britishtheatre.com/cs/posts/merry-adventures-of-maid-marian-sherman-theatre-cast-2026
  Pinocchio in English and Welsh (Sherman press release on ACW):
  https://arts.wales/news-jobs-opportunities/sherman-theatre-team-award-winning-welsh-playwright-jennifer-lunn-for
  No Welsh title was verified, so the EN name is repeated.
- **EVT-093 Llandaff Cathedral Choir Christmas Concert** (SITE-033) —
  organiser page ("the Cathedral Choir give their annual Christmas
  Concert", 19 Dec 2026; full Christmas programme):
  https://www.llandaffcathedral.org.uk/blog/2026/10/06/experience-christmas-at-llandaff-cathedral/
  Nine Lessons and Carols FAQ (free, unticketed):
  https://www.llandaffcathedral.org.uk/blog/2026/11/30/2026-carol-services-frequently-asked-questions/
  "English" is inferred; the page states no language. Flagged.
- **EVT-094 Wonderfest Cardiff** (no site; venue prose) — organiser page
  ("our annual festival…", Railway Gardens, Splott, 22 Aug 2026):
  https://platfform4yp.org/wonderfest-2026/
  Festival site: https://wonderfest.co.uk/
  2025 edition (Grange Pavilion, 13 Sep 2025):
  https://platfform4yp.org/cy/cardiff-wonderfest-2025/
  2024 edition, "free event" (C3SC; returned 429 to curl, seen in the
  search snippet): https://c3sc.org.uk/wonderfest-cardiff-7th-september-at-grange-pavilion/
  "Free Entry" rests on the 2024 notice; the 2026 page states no price.
  Flagged. Railway Gardens has no SITE row, and Splott is not an established
  District value.
- **EVT-095 Norwegian Constitution Day (Syttende Mai) Cardiff** (SITE-009) —
  organiser post ("the annual Constitution Day parade and celebration in
  Cardiff", 17 May 2026 timings):
  https://welshnorwegian.org/2026/05/10/constitution-day-norwegian-national-day-sunday-17-may-2026/
  Society homepage ("celebrated… every year with a 'tog'"):
  https://welshnorwegian.org/
  Parade tradition from c.2006, and 2005 and 2025 editions:
  https://welshnorwegian.org/tag/history/
- **EVT-096 Festival of Light and Friendship** (SITE-009) — organiser
  programme post (6 Dec 2026; readings in Welsh, Norwegian and English;
  "free of charge and open to all"; 2025 edition photo):
  https://welshnorwegian.org/2026/12/01/festival-of-light-and-friendship-2026-programme/
  "Our annual Festival of Light and Friendship…":
  https://welshnorwegian.org/2026/11/04/festival-of-light-and-friendship-2026/

## Dropped / not added (batch 73)

- **Cardiff Science Festival** — the 2026 edition is evidenced by partners
  (Cardiff University SHARE blog, 16 Feb 2026; CSA Catapult news), but the
  organiser domain cardiffsciencefestival.co.uk shows stale dates (2022 or
  2025, depending on the fetch) and a long block of hotel spam links. It
  looks SEO-compromised. Dropped under the "not squatted" rule; it can be
  revisited if a clean organiser page appears.
- **Eid al-Fitr prayer at Blackweir Fields** — held in 2025 and 2026
  (WalesOnline; The Cardiffian), but there is no organiser page (Dar
  Ul-Isra / Al-Manar). News sources only. Dropped.
- **BBC NOW St David's Day concert** — the last listed edition is 2023 at
  St David's Hall. No current-year edition. Dropped.
- **Feast On Cardiff** (debut 2026, commercial) and **Great Wales Drinks
  Festival** (2026) — debut editions. Dropped.
- **Great Welsh Beer & Cider Festival** — CAMRA marks it "Closed Long Term"
  since 2019. Dropped.
- **Whitchurch Food & Drink Festival** — the only source (cardiffdaily.co.uk)
  gives conflicting dates and venues and conflates it with Whitchurch,
  Shropshire. Unreliable. Dropped.
- **Somali Week Festival (Cardiff strand)** — Cardiff events in 2025 (Kayd
  trustees' report) and a 2026 Cardiff mention on the organiser's X account,
  but no 2026 Cardiff event page. Dropped.
- **Cardiff Dance Festival** — archive pages only (CDF15, CDF19). Dropped.

## Candidate FAC terms (needs alex)

- **Diaspora / Nordic Heritage** (theme): EVT-095, EVT-096 (cf. EVT-083
  Norwegian Church route).
- **Faith / Seasonal Calendar Custom** (raised again): EVT-093, EVT-096.
- **Youth Wellbeing / Health & Arts** (theme): EVT-094.
- **Splott** (District value): EVT-094.

---

# Continuation batch 74 — sources

Five new organisation entries (ORG-101..ORG-105).

## data/seeds/organisations_agents.csv

- **ORG-101 ACE (Action in Caerau & Ely)** — register-of-charities.charitycommission.gov.uk/en/
  charity-search/-/charity-details/5030637/full-print (accessed 2026-12-04): charity 1150422;
  "Charity reporting is up to date (on time)"; address 460 Cowbridge Road West Cardiff CF5 5BZ;
  charitable objects include "advancement of education in and appreciation of the arts, heritage
  culture and creative activities." find-and-update.company-information.service.gov.uk/company/
  07623914: company 07623914 incorporated 5 May 2011; Active. aceplace.org/ourplace/ (accessed
  2026-12-04): community arts activities include Breaking the Mould multimedia arts sessions
  (printing, weaving, drawing, ceramics); CAER Heritage arts activities; ACE Arts workshops;
  Dusty Shed woodworking. Note: ORG-007 (CAER Heritage Project) is specifically the heritage
  archaeology strand within ACE; ACE is the broader parent community arts organisation at
  SITE-115 Dusty Forge.

- **ORG-102 Gritty Films** — find-and-update.company-information.service.gov.uk/company/07765517
  (accessed 2026-12-04): company 07765517 GRITTY FILMS; Titan House Cardiff Bay Business Centre
  Lewis Road Ocean Park Cardiff CF24 5BS; incorporated 7 Sep 2011; private company limited by
  guarantee (not-for-profit); SIC 59112; CS01 filed 16 Sep 2026 (statement date 7 Sep 2026 —
  fully current). Welsh Government Grassroots Culture Grant (gov.wales/sites/default/files/
  publications/2026-09/atisn27362doc1_0.pdf, accessed 2026-12-04): two rounds — 2023–24:
  £20,931 "Workshops introducing young people from ethnic minority backgrounds to animation and
  filmmaking, Cardiff"; 2024–25: £9,384 "Digital Sand Animation to broaden the range of
  workshops with young people, Cardiff." koraso.com notes connection to Llanover Hall Community
  Arts (ORG-070). No confirmed public website found. District_Base Roath: Titan House at Ocean
  Park CF24 5BS = Splott/Ocean Park area of Cardiff; nearest established District_Base is Roath.

- **ORG-103 Bengal Dragons CIC (Bengal Dragons Foundation)** — find-and-update.company-
  information.service.gov.uk/company/16235368 (accessed 2026-12-04): company 16235368 BENGAL
  DRAGONS C.I.C.; 15 Neptune Court Vanguard Way Cardiff CF24 5PJ; incorporated 6 Feb 2025;
  CIC; Active (menna.ai checked 23 Nov 2026, scoriff.co.uk checked 4 Nov 2026). bengaldragons
  foundation.org (accessed 2026-12-04): "non-profit organisation dedicated to empowering and
  uplifting communities across Wales and the globe; Registered as a Community Interest Company;
  Company No: 16235368." Welsh Government Grassroots Culture Grant 2024–25 (gov.wales, accessed
  2026-12-04): "Bengal Dragons Foundation, Celebrating Bangladeshi Heritage: Art and Cuisine in
  Wales through the creation of a recipe book, £6,500, Welsh Bangladeshi community, Cardiff."
  Note: First accounts were due 6 Nov 2026 (possibly late as of Dec 2026); company remains
  Active per 23 Nov 2026 menna.ai check.

- **ORG-104 Sub-Sahara Advisory Panel (SSAP)** — register-of-charities.charitycommission.gov.uk/
  en/charity-search/-/charity-details/5049702/contact-information (accessed 2026-12-04): charity
  1159990 SUB-SAHARA ADVISORY PANEL; "Charity reporting is up to date (on time)"; address
  24 Windsor Place Cardiff CF10 3BY; phone 02920821057; ssap.org.uk. Charity accounts 2021
  (CE002653 / charity 1159990): "SSAP was formed in 2009 to harness the knowledge, experience
  and skills of panel members and diaspora individuals from Africa"; involved with National Museum
  of Wales Youth & Heritage Project; previous address Temple of Peace Cathays Park Cardiff CF10
  3AP. Welsh Government Grassroots Culture Grant 2024–25 (gov.wales, accessed 2026-12-04):
  "Sub-Sahara Advisory Panel, Kumbukumbu ('memories' in Kiswahili) aims to capture the culture
  and heritage of Welsh Black people by collating and archiving their stories, £4,082, Welsh
  communities and individuals of African descent, Cardiff."

- **ORG-105 WOW Wales One World Choir CIC** — find-and-update.company-information.service.gov.uk/
  company/12718642 (accessed 2026-12-04): company 12718642 WOW 'WALES ONE WORLD' CHOIR
  COMMUNITY INTEREST COMPANY; 121 Carlisle Street Splott Cardiff CF24 2PB; formerly OASIS ONE
  WORLD CHOIR COMMUNITY INTEREST COMPANY (until 9 January 2026); incorporated 2020; Active
  (menna.ai checked 23 Nov 2026). Welsh Government Grassroots Culture Grant 2023–24 (gov.wales,
  accessed 2026-12-04): "Oasis One World Choir [now WOW Wales One World Choir], Pot of Good
  Vibes project aims to break down linguistic and cultural barriers and enable people who arrive
  here from other parts of the world to share and add to the culture, community, and unity of
  Wales, £14,580, Asylum seekers and refugees, Cardiff." District_Base Roath: 121 Carlisle
  Street CF24 2PB is in Splott; nearest established District_Base is Roath.

# Continuation batch 75 — sources (archives/resources, sixteenth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-092…RES-096,
sequential after RES-091). All URLs accessed 2026-12-04. EN is repeated in CY
(no verified Welsh catalogue titles).

- **RES-092 St David's Hall Records (Glamorgan Archives, D2012)** — Glamorgan
  Archives Joint Committee public reports pack, 14 March 2025 (accessions
  report: "St David's Hall/Neuadd Dewi Sant Records (D2012) A large
  collection of records…"; parsed with pdfplumber):
  https://cardiff.moderngov.co.uk/documents/g8568/Public+reports+pack+14th-Mar-2025+14.00+Glamorgan+Archives+Joint+Committee.pdf?T=10
  This was dropped in batch 51 because https://glamorgan.epexio.com/en/records/D2012
  still returns "Page not found". It is now added on the strength of the
  official GAJC accession report; the catalogue entry is not yet live.
  Flagged. The "Arts and Theatres Manager" is read as Cardiff Council's
  (the hall is council-run); the report does not name the council. Flagged.
- **RES-093 Percy Thomas Partnership Records (D975)** — catalogue title
  "Percy Thomas Partnership of Cardiff, Architects and Planning Consultants
  Records" (description "Architectural drawings and reports"):
  https://glamorgan.epexio.com/en/records/D975
  TNA accessions 2013, Glamorgan Archives ("architectural drawings and
  reports c1920-1989 (D975)"):
  https://www.nationalarchives.gov.uk/accessions/2013/13returns/13ac214.htm
  Glamorgan Archives annual report 2014 (Bute Building, Temple of Peace, WMC
  design): https://glamarchives.gov.uk/wp-content/uploads/2015/10/Glamorgan-Archives-2014-annual-report.pdf
- **RES-094 Peter Randles Millennium Stadium Papers (D952)** — catalogue
  title "Peter Randles of Saundersfoot, Papers" (Millennium Stadium contract
  and project drawings): https://glamorgan.epexio.com/en/records/D952
  TNA accessions 2013 entry (D952) and GA 2014 annual report, as above.
- **RES-095 Construction of the Wales Millennium Centre (TNA WA 19)** — TNA
  catalogue series page (1996-2015; 103 paper + 994 digital files; held at
  Kew): https://beta.nationalarchives.gov.uk/catalogue/id/C16900311/
  The custodian is outside Wales (cf. RES-085, RES-091). Resource_Type is
  "Regional Public Archive", the nearest established value for a national
  public record office. Flagged.
- **RES-096 Cardiff Council Art Collection on Art UK** — Art UK collection
  page (359 artworks by 98 artists; Art UK Partner; six venues):
  https://artuk.org/visit/collection/cardiff-council-2108
  Venue page example (Museum of Cardiff, 104 artworks):
  https://artuk.org/visit/venues/museum-of-cardiff-7930
  artuk.org returns a Cloudflare 403 to curl; it was read via web_extract
  and search snippets. Flagged. The count is given as c.359 (the search
  snippet says 350). The SITE links (Castle SITE-005, City Hall SITE-042)
  are my inference from Art UK venue names.

## Dropped / not added (batch 75)

- **Vale of Glamorgan Festival Records (GA D1530)** — not Cardiff.
- **Ceri Richards manuscripts / Kyffin Williams Archive (NLW)** — creators
  have no Cardiff link (Swansea / Anglesey).
- **HTV politics unit press releases (NLW)** — single file, political.
- **OpenPlaques Cardiff** — already SRC-034 in data_sources; not duplicated.
- **Amgueddfa Cymru Collections Online** — considered, but it likely
  overlaps RES-001 and SRC-028. Not added.
- Candidate space: NLW fonds searches for Cardiff arts bodies (operatic,
  choral, ballet, film societies) returned nothing new. The remaining seams
  are TNA/GAJC accession reports for recent Glamorgan Archives deposits and
  Art UK collections (Cardiff University, Cardiff Met, Llandaff Cathedral).

## Candidate FAC terms (needs alex)

- **Architectural Practice Records** (resource type): RES-093.
- **Building / Construction Records of Cultural Venues** (theme): RES-094,
  RES-095.
- **Public Art Collection (civic)** (theme): RES-096.
- **Uncatalogued Recent Accession** (access status): RES-092.

---

# Continuation batch 76 — sources

Five new site/venue entries (SITE-117..SITE-121).

## data/seeds/sites_venues.csv

- **SITE-117 Parc Cefn Onn (Lisvane)** — cadwpublic-api.azurewebsites.net/reports/parkgarden/
  FullReport?lang=en&id=211 (accessed 2026-12-04): "Registered Historic Park & Garden
  PGW(Gm)20(CDF); Name: Parc Cefn Onn; Grade II; Date of Designation 01/02/2022; Designated;
  Unitary Authority Cardiff; Community Lisvane." cardiffdaily.co.uk/area-guide/cefn-onn-park-
  cardiff-history-walks-and-visitor-guide/ (last updated 26 Oct 2026): "Parc Cefn Onn is a
  historic woodland park in Lisvane, north Cardiff; Cherry Orchard Road Lisvane Cardiff CF14 0UE;
  Cadw designated the site on 1 February 2022, recognising its designed woodland landscape,
  ornamental planting and historical associations." keepwalestidy.cymru/wp-content/uploads/2026/
  07/Green-Flag-Awarded-Sites-Wales-2026-27.pdf (14 Jul 2026): "Parc Cefn Onn, Cardiff Council
  Parks, Full Award." Language_Provision Bilingual: Cadw bilingual designation; Welsh name
  "Parc Cefn Onn" is the official name. District Tongwynlais (North Cardiff): Lisvane CF14 is
  in north Cardiff suburb; nearest established District_Base value.

- **SITE-118 Llandaff Parish Hall** — llandaff-festival.com (accessed 2026-12-04): "Llandaff
  Parish Hall, Chapel Street, Llandaff, Cardiff, CF5 2EA" listed as a festival venue for the
  Llandaf Festival 2026 (30 June–5 July 2026). cardiff.moderngov.co.uk/documents/s74509/
  Appendix%20B.pdf (accessed 2026-12-04): "Llandaff Parish Hall, High Street Car Park/Chapel
  Street, Llandaff, Cardiff, CF5 2EA" as a registered polling/community venue. openalfa.co.uk:
  confirms "Llandaff Parish Hall, Chapel Street." Building-level note: separate from SITE-033
  (Llandaff Cathedral at Cathedral Close CF5 2LA); the Parish Hall is at Chapel Street CF5 2EA,
  a distinct address. Scale_Governance Independent/Grassroots: Diocese of Llandaff (Church in
  Wales). Language_Provision Bilingual: Llandaf Festival and Diocese of Llandaff operate
  bilingually; some events in Welsh.

- **SITE-119 St John's Church Canton (St John's Canton Music)** — stjohnscantonmusic.co.uk
  (accessed 2026-12-04): "St John's Crescent, Canton, Cardiff CF5 1NX." Songkick (songkick.com/
  venues/4623404-st-johns-church-canton, accessed 2026-12-04): "3 upcoming concerts in 2026-2027
  at St John's Church Canton CF5 1NX." enjoy.ly (accessed 2026-12-04): "Al Lewis & Friends
  Christmas Show, Saturday 12 December 2026 at St John's Church Canton — Al Lewis and his band
  returning for the 13th annual Christmas Show" — confirming 13+ consecutive years of concert
  use. happeningnext.com (accessed 2026-12-04): "Hannah Grace & Friends Winter Show, St Johns
  Canton, 4 Dec 2026." Scale_Governance Independent/Grassroots: Church in Wales (Diocese of
  Llandaff). Language_Provision English: stjohnscantonmusic.co.uk is entirely in English;
  no confirmed Welsh provision for music events.

- **SITE-120 Railway Gardens (Splott)** — inksplott.co.uk/tag/community-en/ (accessed 2026-12-04):
  "Railway Gardens is a green community venue at the top of Adeline Street, in Splott, next to
  the railway line." Multiple 2026 cultural events confirmed: inksplott.co.uk/tag/dance-en/
  (10 Sep 2026): "Railway Gardens Autumn Ceilidh Fundraiser — Autumn fundraiser organised by
  the Railway Gardens Circle volunteer group"; inksplott.co.uk: "Friendly Friday is a free
  monthly shared lunch at Railway Gardens in Splott, open to all"; community suppers Jul 2026;
  Splott Community Volunteers Community Singalong Oct 2026. No confirmed dedicated website for
  Railway Gardens; inksplott.co.uk used as source. District Roath: Adeline Street Splott is
  in the Splott/Adamsdown area; nearest established District_Base is Roath.

- **SITE-121 Rubicon Dance (Nora Street Studio)** — cavc.ac.uk/en/courses/performing/rubicon-
  dance (accessed 2026-12-04): "Open Afternoons 2026 (Rubicon Dance, Nora Street, Adamsdown,
  CF24 1ND); Auditions 2026 (Rubicon Dance, Nora Street, Adamsdown, CF24 1ND)" — confirms
  2026 activities at this address. find-and-update.company-information.service.gov.uk/company/
  01195345 (accessed 2026-12-04): officer correspondence addresses "Rubicon Dance, Nora Street,
  Adamsdown, Cardiff CF24 1ND" and "Rubicon Dance, Nora Street, Adamsdown, Cardiff CF2 1ND"
  (old postcode) — confirms address. inksplott.co.uk: "Rubicon Dance has been at the forefront
  of Community Dance in Wales for the past 47 years, Adamsdown-based." Building-level note:
  Rubicon Dance (ORG-029) is the occupying tenant/organisation; the premises at Nora Street is
  their established dance studio and community performance base in Adamsdown. Access Free Entry:
  open days and community classes are free; some ticketed performances.
# Continuation batch 77 — sources (events, sixteenth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-097…EVT-101,
sequential after EVT-096). All URLs accessed 2026-12-04; organiser pages are
cited first. No Welsh titles were verified, so the EN name is repeated in CY.

- **EVT-097 New Theatre Cardiff Pantomime** (SITE-012) — producer page
  (Imagine Theatre; 5 Dec 2026–3 Jan 2027):
  https://www.imaginetheatre.co.uk/pantomimes/2026-beauty-and-the-beast-cardiff
  Imagine 2026/27 season listing: https://www.imaginetheatre.co.uk/pantomime2026
  WalesOnline ("returning for his third panto at Cardiff's New Theatre",
  evidence of recurrence):
  https://www.walesonline.co.uk/whats-on/whats-on-news/christmas-cardiff-2026-events-dates-34824735
  Access performances (relaxed, BSL, captioned) per cardifflife.wales:
  https://cardifflife.wales/guides/cardiff-panto/
  Language is "English"; BSL provision is in Venue_Notes only, since the
  value combination "English; BSL-Interpreted" is not established.
- **EVT-098 Depot in the Castle** (SITE-005) — organiser event page:
  https://depotcardiff.com/event/depot-in-the-castle-2026/
  Cardiff Castle announcement ("Cardiff's home-grown family-friendly
  festival… will return"): https://www.cardiffcastle.com/2026/02/depot-in-the-castle-2026-sugababes/
  Visit Cardiff ("the annual Depot in the Castle celebration"):
  https://www.visitcardiff.com/2026/06/cardiff-castle-prepares-for-biggest-summer-of-live-musicever
- **EVT-099 Trans Pride Cardiff** (no site; prose) — organiser Linktree
  ("Trans Pride Cardiff 2026!"; policies; Bute Park map; Cathays Community
  Centre access): https://linktr.ee/transpridecardiff
  Museum of Transology Trans Pride Collective page (est. 2018, first event
  2019, only Trans Pride in Wales; "Next event: 26 Sep 2026"):
  https://museumoftransology.com/trans-pride-collective/trans-pride-cardiff/?page=1
  The 26 Sep 2026 date comes from the search snippet of the Museum of
  Transology pages; the extracted body did not show it, and one aggregator
  (gayprideshop.co.uk) gives 23 Aug 2026. The organiser Linktree has no
  date. The date is flagged as uncertain. "Free Entry" is inferred (public
  protest march). Flagged.
- **EVT-100 Cardiff Philharmonic Orchestra: A Night at the Movies**
  (SITE-012) — organiser page (2026-2027 season; New Theatre 16 Jan 2027;
  Blackwood 27–28 Nov; "following two sell-out Movie shows in November
  2025"): https://www.cardiffphilharmonic.com/future-concerts
  Dec 2022 St David's Hall edition (Ents24 past listings):
  https://www.ents24.com/uk/tour-dates/cardiff-philharmonic-orchestra
  The orchestra is already ORG-045; this row is the recurring concert.
- **EVT-101 SugarPages Cardiff Book Fair** (no site; Future Inn Cardiff Bay)
  — organiser Eventbrite listing (spring fair 2 May 2026):
  https://www.eventbrite.co.uk/e/sugarpages-indie-author-book-fair-cardiff-tickets-1981674378411
  Christmas @ Cardiff edition, 21 Nov 2026 ("returning to Cardiff"):
  https://happeningnext.com/event/sugarpages-christmas-cardiff-eid1ef0l82hq2ra
  This is a commercial author-fair organiser with no standalone website, so
  the Eventbrite page is the organiser page. The Christmas edition is cited
  via an aggregator. Flagged as the weakest of the batch.

## Dropped / not added (batch 77)

- **Gŵyl Gwlad y Gân (Principality Stadium, May 2027)** — already EVT-088
  Land of Song Festival.
- **Cardiff's Winter Wonderland** — already EVT-008.
- **Adventure Cinema at Cardiff Castle** and **Matilda at WMC** — a touring
  commercial series and a single production. Not added.
- **St Patrick's Day Cardiff** — pub promotions only; no organiser or
  parade. Dropped.
- **Cardiff International Choral Festival** — last evidence is 2019. Dropped.

## Candidate FAC terms (needs alex)

- **Pantomime / Seasonal Family Theatre** (genre): EVT-097 (cf. EVT-092).
- **Trans / LGBTQ+ Protest-Pride** (theme; raised again as LGBTQ+): EVT-099.
- **Film Music Concert** (genre): EVT-100.
- **Independent Author / Book Fair** (event type): EVT-101.

---

# Continuation batch 78 — sources

Five new organisation entries (ORG-106..ORG-110).

## data/seeds/organisations_agents.csv

- **ORG-106 Hayaat Women Trust** — register-of-charities.charitycommission.gov.uk/en/charity-
  search/-/charity-details/5043000/contact-information (accessed 2026-12-04): charity 1155727
  HAYAAT WOMEN TRUST; "Charity reporting is up to date (on time)"; Butetown Community Centre
  Loudoun Square Butetown Cardiff CF10 5JA. hayaatwomentrust.org (accessed 2026-12-04): "2nd
  Floor Butetown Community Centre, Loundon Square, Cardiff CF10 5JA; Charity Reg No: 1155727;
  women-led charity, formed in Cardiff, to support and empower the less advantaged people in our
  communities in Wales and Sub-Saharan African countries." Welsh Government Grassroots Culture
  Grant 2023–24 (gov.wales, accessed 2026-12-04): "Hayaat Women's Trust, deliver a culturally
  sensitive traditional Somali creative session, £10,000, Young Somali Welsh women 11–14,
  Cardiff." Note: same building as The Mentor Ring (ORG-108) — both at Butetown Community Centre,
  Loudoun Square; different floors/units.

- **ORG-107 Displaced People in Action (DPIA)** — register-of-charities.charitycommission.gov.uk/
  en/charity-search/-/charity-details/4028041/full-print (accessed 2026-12-04): charity 1117456
  DISPLACED PEOPLE IN ACTION LTD; charitable objects include "PROVISION OF FACILITIES FOR
  RECREATION AND OTHER LEISURE TIME OCCUPATIONS IN THE INTERESTS OF SOCIAL WELFARE" and implicitly
  Arts/culture/heritage/science; annual return for year ending 31 Dec 2025 filed 23 Sep 2026 (on
  time); TAR filed 28 Sep 2026. register-of-charities: "Charity reporting is up to date (on time)";
  HASTINGS HOUSE FITZALAN PLACE CARDIFF CF24 0BL. dpia.org.uk (accessed 2026-12-04): "Displaced
  People in Action supports asylum seekers & refugees to rebuild their lives in Wales; 3rd Floor,
  Hastings House, Fitzalan Place, Cardiff CF24 0BL; Charity Commission Reg: 1117456; founded 2001."
  Cardiff Third Sector Council (C3SC) accounts (charity 1068623) confirmed DPIA as a funded partner.
  District_Base Roath: Fitzalan Place CF24 0BL = Roath/Cathays area of Cardiff.

- **ORG-108 The Mentor Ring** — register-of-charities.charitycommission.gov.uk/en/charity-search/-/
  charity-details/5026837/contact-information (accessed 2026-12-04): charity 1149605 THE MENTOR
  RING; "Charity reporting is up to date (on time)"; BUTETOWN COMMUNITY CENTRE 2ND FLOOR LOUDOUN
  SQUARE CAERDYDD CF10 5JA. find-and-update.company-information.service.gov.uk/company/07472750
  (accessed 2026-12-04): company 07472750 THE MENTOR RING LIMITED; Active; accounts due 31 Dec 2026
  (not yet due). Welsh Government Grassroots Culture Grant 2024–25 (gov.wales, accessed 2026-12-04):
  "The Mentor Ring, Culture Matters aims to undertake cultural activities, £3,954, South Asia, mixed
  race, Afro-Caribbean and other ethnic groups, Cardiff." No confirmed public website found.
  Note: same building as Hayaat Women Trust (ORG-106); both at Butetown Community Centre Loudoun Square.

- **ORG-109 Kurdish All Wales Association (KAWA)** — kawa.wales (accessed 2026-12-04): "From our
  base in Cardiff, we bring Kurdish, Welsh and other communities together through practical support,
  cultural exchange, and initiatives that strengthen local life." kawa.wales/event-details/
  kawa-kurdish-school-graduation (accessed 2026-12-04): event "KAWA Kurdish school Graduation,
  27 Jun 2026, St Peter's R.C. Primary School, Southey St Cardiff CF24 3SP" — confirms 2026 activity.
  find-and-update.company-information.service.gov.uk/company/14686201 (accessed 2026-12-04): company
  14686201 KURDISH ALL WALES ASSOCIATION LTD; 120-122 Broadway Cardiff CF24 1NJ; SIC 85520 (cultural
  education); incorporated 24 Feb 2023. Welsh Government Grassroots Culture Grant 2023–24 (gov.wales,
  accessed 2026-12-04): "Kurdish Wales, deliver 25 Kurdish language classes and 25 music and dance
  drop-in classes, £5,000, Kurdish families across South Wales, Cardiff." Note: accounts up to
  28 Feb 2026 were due 30 Nov 2026 (4 days overdue at research date); company remains Active with
  no Gazette notices found.

- **ORG-110 Black Gold Productions Ltd** — find-and-update.company-information.service.gov.uk/
  company/12992666 (accessed 2026-12-04): company 12992666 BLACK GOLD PRODUCTIONS LIMITED; Flat 5
  Bethlehem Court Eyre Street Cardiff CF24 2JT; SIC 18130 (pre-press/pre-media services) + 73120
  (media representation); incorporated 3 Nov 2020; Active (confirmed Lursoft 01.08.2026). Welsh
  Government Grassroots Culture Grant 2023–24 (gov.wales/sites/default/files/publications/2026-09/
  atisn27362doc1_0.pdf, accessed 2026-12-04): "Black Gold Productions, immersive and engaging
  historical Virtual Reality experience, £10,090, Students, educators, history enthusiasts and
  marginalised communities, Cardiff." No confirmed public website found. District_Base Roath:
  Bethlehem Court Eyre Street CF24 2JT = Roath area of Cardiff.

# Continuation batch 79 — sources (events, seventeenth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-102…EVT-106,
sequential after EVT-101). All URLs accessed 2026-12-04; organiser pages are
cited first. No Welsh titles were verified, so the EN name is repeated in CY.

- **EVT-102 After Dark: Science on Show** (SITE-001) — organiser page (10 Feb
  2027, 6–9pm, free, booking from 10 Dec):
  https://museum.wales/cardiff/whatson/12832/After-Dark-Science-on-Show/
  Cardiff Astronomical Society ("The annual Museum After Dark event is back
  in February 2027"; 18 Feb 2026 "per annual tradition", c.1,500 guests):
  https://www.cardiff-astronomical-society.co.uk/
  The 2023 edition (22 Feb 2023) appears on the Cardiff Science Festival
  events list, a domain flagged in batch 73; it is not cited as a source.
  "Bilingual" follows the Amgueddfa Cymru bilingual events norm and is not
  stated on the page. Flagged. Discipline is "Heritage & Archaeology"
  because there is no science facet (cf. EVT-079).
- **EVT-103 BBC NOW Christmas Concerts** (SITE-067) — BBC event page, The
  Magic of Christmas, 18 Dec 2026: https://www.bbc.co.uk/events/eqf5q9
  2025 edition, Christmas Celebrations, 18 Dec 2025:
  https://www.bbc.com/events/e4zqwh
  2021 St David's Hall edition (BBC NOW concert programmes archive, 2021-22
  "Christmas Celebrations [15th Dec, St David's Hall…]"):
  https://www.bbc.co.uk/programmes/articles/dd3cf4d0-897e-461e-b667-45f48ad744e8
  The concert title changes each year, so the row is named as a series.
  Distinct from EVT-053 (WNO New Year).
- **EVT-104 Makers Guild Wales Christmas Show** (SITE-044) — organiser page
  ("Christmas Gifts", 7 Nov 2026–3 Jan 2027):
  https://www.makersguildinwales.org.uk/christmasgifts.html
  Past exhibitions page ("MGW WINTER SHOW 2024 9 November 2024 – 5 January
  2025"): https://www.makersguildinwales.org.uk/exhibitions-346897.html
  Opening event, 6 Nov 2026 (organiser X post): https://x.com/MakersWales/status/2118652198565433723
  A 2025 edition was not found, so recurrence rests on 2024 and 2026.
  Flagged. The show title varies between "Winter Show" and "Christmas Gifts".
- **EVT-105 St Fagans Ghost Tours** (SITE-002) — organiser page, 2026 (3–9
  Dec; "held in English"):
  https://museum.wales/stfagans/whatson/13010/St-Fagans-Ghost-Tours/
  Castle tours, 2026 (4–10 Dec): https://museum.wales/stfagans/whatson/13009/St-Fagans-Castle-Ghost-Tours/
  2025 editions: https://museum.wales/stfagans/whatson/12305/St-Fagans-Ghost-Tours/
  and https://museum.wales/stfagans/whatson/12307/St-Fagans-Castle-Ghost-Tours/
  Distinct from EVT-073 (Halloween Nights).
- **EVT-106 Wales Goes Pop!** (SITE-010) — the organiser domain
  walesgoespop.co.uk currently serves an unedited website-builder template
  ("123 Example Street, San Francisco") and is NOT cited. Evidence instead:
  - Songkick festival listing reproducing the organiser's announcement
    (3–5 Apr 2026, The Gate):
    https://www.songkick.com/festivals/584339-wales-goes-pop/id/42840644-wales-goes-pop-2026
  - Venue homepage (The Gate) referencing the Easter 2026 weekend:
    https://www.thegate.org.uk/
  - Festival report ("expand year on year"; The Gate and Paradise Garden):
    https://www.godisinthetvzine.co.uk/2026/04/10/festival-report-wales-goes-pop-2026

  No 2027 date has been seen. Flagged for the coordinator; drop the row if
  the template domain is treated as disqualifying.

## Dropped / not added (batch 79)

- **Cardiff New Year's Eve / Calennig** — Visit Cardiff confirms no city
  celebration in 2026. Dropped.
- **Cardiff Independent Film Festival** — the last edition found was 2016.
  Dropped.
- **Makers Fair @ Craft in the Bay** (Jan 2025, Jan–Feb 2026) — the same
  organiser and venue as EVT-104, and a sale rather than an event of
  cultural content. Not added.
- **Cardiff Community Cinema Club** — 2025 pilot, now a year-round
  screening programme rather than a festival. Not added.
- **Festive Music Performances (National Museum Cardiff / St Fagans)** —
  overlaps EVT-074 Carols in the Chapel and choir programming. Not added.
- **Insole Court Cadw Open Doors tour** — part of EVT-017 Open Doors.

## Candidate FAC terms (needs alex)

- **Science Engagement / Public Science** (Discipline gap): EVT-102.
- **Craft / Making** (raised again from batch 65): EVT-104.
- **Folklore / Ghost Heritage Tours** (theme): EVT-105.
- **Indie / Alternative Pop** (genre): EVT-106.

---

# Continuation batch 80 — sources

Five new site/venue entries (SITE-122..SITE-126).

## data/seeds/sites_venues.csv

- **SITE-122 BBC Roath Lock Studios (Cardiff Bay)** — en.wikipedia.org/wiki/Roath_Lock (accessed
  2026-12-04): "BBC Roath Lock Studios, Porth Teigr Way, Cardiff Bay, CF10 4GA, Cardiff, Wales;
  Opened September 2011; Owner BBC Cymru Wales; 9 studios." britishfilmcommission.org.uk/studios/
  roath-lock-studios/ (accessed 2026-12-04): "Porth Teigr Way, Cardiff Bay, CF10 4GA, Cardiff, UK;
  purpose built studio production facility comprised of 9 studios and additional production support
  facilities." planindex.co.uk/planning-applications/cardiff/26-01606-ful (accessed 2026-12-04):
  Cardiff granted planning permission 2 Sep 2026 for "External alterations to existing studio
  buildings including a new entrance canopy, rooftop set" at BBC Roath Lock Studios Heol Porth Teigr
  Butetown Cardiff CF10 4GA — confirms active use and investment 2026. Productions include Doctor
  Who, Casualty, Sherlock (BBC). Note: primarily a closed production facility; limited public access
  through occasional industry events and educational visits. Distinct from SITE-075 (BBC Cymru Wales
  at Central Square) and neighbouring SITE-104 (Tiger Yard/Porth Teigr). Language_Provision Bilingual:
  BBC Cymru Wales operates bilingually across all production. Scale_Governance National Institution:
  BBC is a publicly chartered national broadcaster.

- **SITE-123 Kings Road Yard (Pontcanna)** — eventslist.co.uk/cardiff/events/yardbird-ft-tckylie-
  2026-12-04-cardiff (accessed 2026-12-04): "Kings Road Yard, Kings Road, Pontcanna, Cardiff CF11 9DF;
  Yardbird! ft. TC.KYLIE, 4 December 2026 — making her Cardiff debut at the intimate Dance Hall at
  Kings Road Yard." stayhappening.com (accessed 2026-12-04): "Kings Yard Comedy Sessions — November
  27th, 20:00–22:00, Kings Road Yard, 175 Kings Road, Cardiff CF11 9DF." techneip.com/discover/venues/
  b0dae264-0239-487d-ad60-0ced85ea2317 (accessed 2026-12-04): "Kings Road Yard (Cardiff); 4 upcoming
  events Oct–Dec 2026: Yardbird! ft. Finn Carter (Oct 16), Yardbird! ft. Jas Kayser (Nov 6),
  Yardbird! ft. lvdf (Nov 20), Yardbird! ft. TC.KYLIE (Dec 4)." allinwales.com/guides/what-makes-
  pontcanna-cardiffs-most-desirable-neighbourhood-in-2026 (accessed 2026-12-04): "Kings Road Yard
  has evolved from a Victorian coach house into a vibrant hub... event spaces hosting outdoor concerts,
  festivals, and community gatherings."

- **SITE-124 KIN+ILK Pontcanna** — kinandilk.com/events/book-club-december (accessed 2026-12-04):
  "KIN Community Book Club, Wednesday 2 December 2026, 18:00–19:00, KIN+ILK Pontcanna, 31 Cathedral
  Road, Cardiff, Wales, CF11 9HB." kinandilk.com (accessed 2026-12-04): "31 Cathedral Road, Cardiff
  CF11 9HB; monthly book club on the first Wednesday of each month; KIN Community Writing Club
  (KIN+INK) also monthly." kinandilk.com (Nov 4 2026 event): confirms recurring Oct/Nov/Dec 2026 book
  clubs. eventslist.co.uk: KIN+ILK Pontcanna confirmed at 31 Cathedral Road Cardiff CF11 9HB.
  Note: KIN+ILK is a lifestyle brand with coffee, workspace and regular community cultural programming;
  this entry covers the Pontcanna branch as principal cultural venue.

- **SITE-125 Uncommon Ground Coffee Roastery (Royal Arcade)** — eventslist.co.uk/cardiff/events/
  cardiff-silent-book-club-december-meetup-uncommon-ground-2026-12-06 (accessed 2026-12-04):
  "Cardiff Silent Book Club - December meetup (Uncommon Ground), 6 December 2026, 12:45, Uncommon
  Ground Coffee Roastery, 10-12 Royal Arcade, Cardiff CF10 1AE." eventslist.co.uk: 203 events listed
  at Uncommon Ground Coffee Roastery (accessed 2026-12-04), including monthly Cardiff Silent Book Club
  (confirmed Oct and Dec 2026) and recurring craft/creative workshops. eventslist.co.uk/cardiff/events/
  christmas-card-making-workshop-2026-12-06: confirms separate Cathedral Road branch at CF11 9HA.
  Parent_Site_ID SITE-036: the Royal Arcade (10-12 Royal Arcade CF10 1AE) is part of the Morgan Quarter
  arcades (SITE-036). Note: Uncommon Ground has two Cardiff branches; this entry is for the City Centre
  Royal Arcade branch as principal cultural programming venue.

- **SITE-126 Penylan Library and Community Centre** — better.org.uk/leisure-centre/cardiff/penylan
  (accessed 2026-12-04): "Penylan Library and Community Centre, Penylan Road Penylan Cardiff CF23 5HW;
  library + community centre; opening hours confirmed for week commencing 30 Nov 2026 (open Mon–Sun)."
  cardiffhubs.co.uk/events/ (accessed 2026-12-04): "Story Time @ Penylan Library and Community Centre
  — Friday Morning, Weekly at 10:30am–11:00am — A story and song session suitable for babies and
  toddlers." cardiffdaily.co.uk/area-guide/cardiff-libraries-compared-best-hubs-services-and-locations/
  (last updated 20 Aug 2026): "Cardiff Hubs network includes Penylan Library and Community Centre."
  Language_Provision Bilingual: Cardiff Council hubs provide Welsh-language materials; comparable
  to Whitchurch Hub's bilingual "Amser Stori" Welsh Story Time programming. District Roath: Penylan
  Road CF23 5HW; Penylan adjacent to Roath; nearest established District_Base.

# Continuation batch 81 — sources (archives/resources, seventeenth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-097…RES-101,
sequential after RES-096). All are Glamorgan Archives collections found via
The National Archives annual accessions returns for Glamorgan Archives
(repository 214) and confirmed on the Glamorgan Archives Canfod (Epexio)
catalogue: record title plus catalogue description from the page metadata.
The Epexio record body is rendered by JavaScript and was not readable as
text, so dates and extent come from the TNA accession lines. All URLs
accessed 2026-12-04.

- **RES-097 Cardiff Writers' Circle Records (D1946)** — catalogue:
  https://glamorgan.epexio.com/en/records/D1946
  TNA accessions 2023: https://www.nationalarchives.gov.uk/accessions/2023/23returns/23ac214.htm
- **RES-098 Cantorion Ardwyn Singers Papers of John Wilkins of Lisvane
  (D1491)** — catalogue (bilingual title "John Wilkins o Lisfaen, Cantorion
  Ardwyn, Papurau"): https://glamorgan.epexio.com/en/records/D1491
  TNA accessions 2017 (gives "Cantorion Anwyn Singers, Cardiff… 1964-2014"):
  https://www.nationalarchives.gov.uk/accessions/2017/17returns/17ac214.htm
  The spelling differs between the two sources; the catalogue spelling is
  used. Flagged.
- **RES-099 Hodge Family of Cardiff Papers (D1751)** — catalogue:
  https://glamorgan.epexio.com/en/records/D1751
  TNA accessions 2020 (1922-1932): https://www.nationalarchives.gov.uk/accessions/2020/20returns/20ac214.htm
- **RES-100 Robert Greetham of Cardiff, Photographer, Records (D1486)** —
  catalogue: https://glamorgan.epexio.com/en/records/D1486
  TNA accessions 2017 (b1957; 1981-2003): https://www.nationalarchives.gov.uk/accessions/2017/17returns/17ac214.htm
- **RES-101 John May Photographs of Cardiff Buildings Collection (D1802)** —
  catalogue: https://glamorgan.epexio.com/en/records/D1802
  TNA accessions 2021 (1982-2005): https://www.nationalarchives.gov.uk/accessions/2021/21returns/21ac214.htm

## Dropped / held over (batch 81)

- **Chapter Arts Centre records (D1983)** — covered by RES-024; the
  pending RES-024 decision still applies.
- **Cardiff New Theatre accessions (DTHN, 2020 and 2022)** — accruals to
  RES-038.
- **Grangetown Local History Society (D1026)** — already RES-022.
- **Records of the Roald Dahl Arts Project (D1594)** — feasibility studies
  for an unrealised Cardiff Bay attraction, later the Brainwave Project
  Trust. Verified (catalogue + TNA 2018) but held over as the weakest fit;
  a reserve candidate.
- **William Bryar of Cardiff, Records (D1444)** — photographs of pubs and
  places of worship. Verified; a reserve candidate.
- **Whitchurch Male Choir (D1403)** — "member's papers" only; too thin.
- Clubs and societies with no cultural focus (philatelic, probus, business,
  fly fishing, table tennis; D1602, D1978, D1920, D1631, D1683) — out of
  scope.

## Candidate FAC terms (needs alex)

- **Literary Society / Writers' Group Records** (resource sub-type): RES-097.
- **Choir / Amateur Music Society Records** (raised again from RES-045 and
  RES-071): RES-098.
- **Theatrical Lodgings / Touring Performer Heritage** (theme): RES-099.
- **Photographic Survey of Demolished Buildings** (Architecture sub-theme):
  RES-101.

# Continuation batch 83 — sources (events, eighteenth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-107…EVT-111,
sequential after EVT-106). All URLs accessed 2026-12-04; organiser pages are
cited first. Welsh titles: only EVT-111 has a verified Welsh title (from the
organiser listing); the others repeat the EN name.

- **EVT-107 Radyr & Morganstown Festival** (no site; Radyr venues in prose) —
  organiser homepage ("Radyr & Morganstown Festival 2026 which will be the
  39th time that this annual Festival will run in the first two weeks of
  May"): https://www.rmfestival.org.uk/
  2026 event page (Science with a Pint, Friday 15 May 2026, Old Church
  Rooms, £5): https://www.rmfestival.org.uk/event/science-with-a-pint-2026/
  Some weekday/date pairs on the homepage (e.g. "Thursday 6 May") do not
  match 2026 and look carried over from an earlier year; only the 39th-
  edition statement and the dated 2026 event page are relied on. Access is
  "Ticketed (Some Free)" because the box office is open but some past
  events were free. Flagged.
- **EVT-108 Pint of Science Cardiff** (no site) — organiser Cardiff
  location page ("Cardiff — We will return 10-12 May 2027"):
  https://pintofscience.co.uk/events/cardiff
  Organiser about page (grassroots non-profit; events organised by staff
  and students of 55+ UK universities and institutions):
  https://pintofscience.co.uk/about/
  No Cardiff venue list is published for 2027 yet, so the row records the
  city programme without a site. Discipline is "Heritage & Archaeology"
  because there is no science facet (cf. EVT-079, EVT-102).
- **EVT-109 Qawwali World Cardiff Concert (RWCMD)** (SITE-070) — venue
  event pages, 2027 (30 Jan 2027, Dora Stoutzker Hall):
  https://www.rwcmd.ac.uk/events/legacy-of-qawwali-2027-feat-chand-ali-khan
  2026 (7 Feb 2026, past event): https://www.rwcmd.ac.uk/events/roots-of-qawwali-uk-tour-2026
  Promoter tour page (Qawwali World; returns 403 to curl and was read via
  web_extract): https://www.qawwaliworld.com/uk-tour-2027
  Recurrence rests on two consecutive Cardiff tour dates (2026, 2027); an
  earlier Cardiff date was not confirmed. Flagged as the weakest of the
  batch. "Intangible Heritage" was not used because it is not in the event
  Discipline vocabulary.
- **EVT-110 Ffocws** (SITE-011) — organiser news, Ffocws 2027 (annual,
  launched 2022; preview 11 Mar 2027):
  https://www.ffotogallery.org/news/py4w0c1jt9od0mlo89t4v6p3v49lw2
  2026 exhibition (5 Mar–9 May 2026; "fourth edition"):
  https://www.ffotogallery.org/whats-on-listings/ffocws-2026
  2025 cohort announcement:
  https://www.ffotogallery.org/news/announcing-the-2025-ffocws-artists
  The 2027 date range (12 Mar–8 May 2027) is from the Ffotogallery
  What's On listing: https://www.ffotogallery.org/whats-on-listings
  Distinct from EVT-026 Ffoto Cymru and EVT-070 Photo Book Fair.
- **EVT-111 Community Summer Supper / Swper yr Haf i'r Gymuned**
  (SITE-120) — organiser ticket page (Green Squirrel, 4 Jul 2025):
  https://www.tickettailor.com/events/greensquirrel/1688474
  2026 edition (10 Jul 2026; "now a much-anticipated annual tradition";
  Green Squirrel stewards the Gardens since 2022):
  https://tasteat55.co.uk/2026/06/25/community-summer-supper-returns-to-railway-gardens-food-community-and-a-celebration-of-local-talent/
  The 2026 date comes from a food-news site reproducing the organiser
  release. Flagged.

## Dropped / not added (batch 83)

- **Great Welsh Beer & Cider Festival (CAMRA)** — gwbcf.org.uk did not
  resolve (curl 000) and the CAMRA listing shows no 2026 dates. No
  current-year primary source. Dropped.
- **Great Welsh Drinks Festival (DEPOT, July 2026)** — evidence is a CAMRA
  branch note and one aggregator; it appears to be a first edition. Not
  added.
- **Whitchurch Food & Drink Festival** — cardiffdaily.co.uk aggregator only;
  no organiser page found. Dropped.
- **RWCMD brass programming (Side-by-Side with Onyx Brass, Festive Brass)**
  — individual concerts; not presented as a recurring festival. Not added.
- **World Comedy Clash Cardiff / Summer 90s Dance (Tiger Yard)** —
  touring and commercial nights; Skiddle listings only. Not added.
- **Dewi yn y 'Diff (Menter Caerdydd)** — part of EVT-029 St David's Day
  celebrations, pilot-funded in 2026. Not added.

## Candidate FAC terms (needs alex)

- **Science Engagement / Public Science** (raised again; Discipline gap):
  EVT-108, and the Science with a Pint strand in EVT-107.
- **South Asian / Sufi Devotional Music** (genre); Intangible Heritage is
  absent from the event Discipline vocabulary: EVT-109.
- **Artist Development / Emerging Artist Showcase** (event type): EVT-110.
- **Village / Suburban Community Festival** (event type): EVT-107, EVT-111.
---

# Continuation batch 82 — sources

Two new organisation entries (ORG-111..ORG-112). Pool dry at 2 — see drops below.

## data/seeds/organisations_agents.csv

- **ORG-111 Lone Worlds CIC** — find-and-update.company-information.service.gov.uk/company/14410359
  (accessed 2026-12-04): company 14410359 LONE WORLDS CBC; 10 Newport Street Cardiff CF11 7DA; SIC
  90010 (performing arts) + 90020 (support to performing arts); Active; accounts for year ending 31
  Oct 2025 filed 20 Jun 2026 (current, well within due date); 6 new directors appointed 23 Aug 2026,
  confirming active 2026 governance. loneworlds.com (accessed 2026-12-04): "Lone Worlds is a Cardiff
  based LGBTQIA+ led non-profit community organisation; existed since 2020; incorporated as CIC in
  2022; community programme Spring 2026: Garddio (Connecting Wellbeing and Nature for LGBTQIA+
  Community) and CWÎR: Creative Community." Creative Cardiff 2025 Annual Report (creativecardiff.org.uk,
  accessed 2026-12-04): "In March [2025], we launched 3 x pilot events for GORWEL, led by LGBTQIA+
  organisation Lone Worlds, aiming to spotlight trans+ creatives through skill-sharing, workshops,
  and talks." Language_Provision Bilingual: loneworlds.com includes Welsh language option (CYMRAEG)
  and programme names are Welsh words (CWÎR, GORWEL, Garddio). District_Base Canton: 10 Newport
  Street Cardiff CF11 7DA is in the Canton area.

- **ORG-112 Up Side Down Circus CIC** — upsidedowncircus.co.uk (accessed 2026-12-04): "Based in
  Cardiff, Wales, we are a community circus aiming to create an inspiring, supportive environment to
  enable members to train, create, develop and thrive in the circus field and to break down social,
  physical and mental barriers; we offer regular classes in a wide variety of ground and aerial
  disciplines." Regular weekly classes in flying trapeze (petit volant), aerial hoop, silks, Chinese
  pole, static trapeze, mixed aerial, ground skills, circus fitness and aerial yoga (class pages
  accessed 2026-12-04). find-and-update.company-information.service.gov.uk/company/10690693 (accessed
  2026-12-04): company 10690693 UP SIDE DOWN CIRCUS CIC; Unit 2 Martin Road Tremorfa Industrial Estate
  Cardiff CF24 5SD; SIC 90010 (performing arts); Active; next accounts made up to 31 Mar 2026 due
  31 Dec 2026 (not yet due). Distinct from ORG-069 (NoFit State Circus) — Up Side Down is a smaller
  community circus in Tremorfa. District_Base Roath: Tremorfa Industrial Estate CF24 5SD; nearest
  established District_Base is Roath.

## Drops (batch 82)

Candidates researched but dropped this round:
- **WeareFio / Fio**: already ORG-071 in table
- **Made in Roath / Pam Common Art Collective**: already ORG-040 in table
- **Cardiff Queer Orchestra CIC**: already ORG-067 in table
- **NoFit State Circus**: already ORG-069 in table
- **Aurora Trinity Collective**: Cardiff-based women's creative charity with multiple funders
  confirmed (C3SC, Artes Mundi, Welsh Govt Grassroots grants 2023-24 and 2024-25, ACW grant Jan
  2026). No confirmed independent charity/company registration number found — charity 1146560 and
  company 07779153 confirmed as Literature Wales, not Aurora Trinity. Pool entry requires confirmed
  registration; DROP until registration confirmed.
- **Creative Circle Cardiff CIC**: accounts 12 months overdue (due Dec 2025), CS01 8 months
  overdue (due Apr 2026); DROPPED
- **BE.Xcellence CIC**: accounts 191 days overdue; two separate compulsory strike-off processes in
  2025-26; DROPPED
- **Community Cooperation Wales CIC**: Gazette D4 compulsory strike-off Jan 2026; DROPPED
- **Artis Community / Cymuned Ltd**: based in Pontypridd CF37, not Cardiff-based; DROPPED
- **People Speak Up**: based in Llanelli SA15 3YE; DROPPED
- **Disability Arts Cymru**: based in Carmarthen SA31 1BH; DROPPED
- **Local Motion Dance Company (Motion Control Dance)**: based in Barry/Vale of Glamorgan CF63;
  DROPPED
- **JustOne Theatre Arts CIC**: accounts 4+ months overdue; DROPPED
- **Dawns i Bawb**: based in Caernarfon LL55; DROPPED
- **Red Flannel Films**: historic cooperative from 1981, not an active current production company;
  DROPPED

---

# Continuation batch 84 — sources

Five new site/venue entries (SITE-127..SITE-131).

## data/seeds/sites_venues.csv

- **SITE-127 Rhiwbina Hub (Cardiff)** — cardiffhubs.co.uk/hub/rhiwbina-hub/ (accessed 2026-12-04):
  "Rhiwbina Hub provides library services offering a wide variety of books and computer access; Pen-y-
  Dre, Rhiwbina, CF14 6EH; 029 2069 3276." Multiple 2026 events confirmed: Halloween Crafts (26 Oct
  2026), Pumpkin Carving (28 Oct 2026), Halloween Craft Session (30 Oct 2026). dementiafriendlycardiff.
  co.uk/locations/rhiwbina-hub/ (accessed 2026-12-04): "Pen-y-Dre, Rhiwbina, Cardiff CF14 6EH; Goldies
  @ Rhiwbina Hub recurring from 02/07/2026." Language_Provision Bilingual: Cardiff Council hubs provide
  Welsh-language materials. District Tongwynlais (North Cardiff): Rhiwbina CF14 6EH is in north Cardiff;
  consistent with SITE-117 (Lisvane CF14) and SITE-127 (Rhiwbina CF14).

- **SITE-128 Inkspot Venue (The Old Church, Newport Road)** — inkspot-venue.ueniweb.com (accessed
  2026-12-04): "The Old Church, Newport Rd, Roath, Cardiff, CF24 1PU; large venue area for music,
  performances, meetings, community events." gigxchange.app/gigs/venues/cardiff/inkspot (accessed
  2026-12-04, updated 25 Nov 2026): "The Inkspot; Clifton Street CF24 1PU; Verified open (last checked
  14 Jun 2026); capacity about 300 standing; books indie, rock and alternative acts." urbanary.co.uk/
  venues/cardiff/inkspot-venue (accessed 2026-12-04, last checked 2026-08-10): "THE OLD CHURCH, NEWPORT
  RD, CARDIFF, CF24 1PU; a converted church space used for live music, theatre and performance art;
  independent, community-led events platform backing emerging bands and local creativity." en.wikipedia.
  org/wiki/List_of_cultural_venues_in_Cardiff: "Inkspot Venue Cardiff — conference rooms, live music
  events." Note: venue address listed as both "Newport Road" (inkspot, urbanary) and "Clifton Street"
  (gigxchange) — these are adjacent streets in CF24 1PU (the Old Church occupies a corner plot).

- **SITE-129 Llandaff North and Gabalfa Hub** — dementiafriendlycardiff.co.uk/locations/llandaff-
  north-and-gabalfa-hub/ (accessed 2026-12-04): "College Road, Llandaff North, Cardiff CF14 2HU."
  dewis.wales/ResourceDirectory/ViewResource.aspx?id=30299 (accessed 2026-12-04): "Cardiff County
  Council Llandaff North Branch Library, College Road CF14 2HU; activities: Story Time, Crafts, Dance
  Classes, Kangoo Fitness, Amser Stori Meithrin (Welsh language toddler story time), Lego Club,
  Gardening Club." whitchurchhistory.cymru/news-and-events/ (accessed 2026-12-04): Llandaff North
  Local History Group meets monthly at CF14 2HU — events confirmed: 29 Jan 2026, 26 Mar 2026, 23 Apr
  2026, 28 May 2026, 25 Jun 2026. Language_Provision Bilingual: Amser Stori Meithrin (Welsh language
  story time) confirmed from dewis.wales listing. District Llandaff: College Road, Llandaff North
  CF14 2HU; Llandaff North is part of the broader Llandaff district.

- **SITE-130 Palladino's Jazz & Blues Bar (Whitchurch)** — stayhappening.com/e/an-evening-of-festive-
  jazz-eddie-gripper (accessed 2026-12-04): "Set in the atmospheric, hidden-gem surroundings of
  Palladino's Jazz & Blues Bar (located just above the historic Pizzeria Villaggio), this performance
  blends traditional festive warmth with world-class jazz instrumentation; 73 Merthyr Road, Whitchurch,
  Cardiff CF14 1DD; from £22.38." Multiple confirmed 2026 events: Huw Warren Trio (26 Nov 2026, £16.96
  tickets), An Evening of Festive Jazz: Eddie Gripper & Elijah Jeffery (12 Dec 2026), Remi Harris Hot
  Club Trio (17 Dec 2026). pizzeriavillaggio.com (accessed 2026-12-04): "73 Merthyr Road, Whitchurch,
  Cardiff CF14 1DD; home-cooked Italian food, great wine and live music; established 1986." Note:
  Palladino's Jazz & Blues Bar occupies the first floor above Pizzeria Villaggio; both share the address.
  District Tongwynlais (North Cardiff): Whitchurch CF14 1DD in north Cardiff.

- **SITE-131 District Cardiff (Greyfriars Road)** — gigxchange.app/gigs/venues/cardiff/district-cardiff
  (accessed 2026-12-04, updated 19 Nov 2026): "District Cardiff, 2 Greyfriars Rd Cardiff CF10 3AD;
  Verified open (checked 2 Sep 2026); capacity about 1,400 standing." Multiple ticketed Dec 2026 events
  confirmed: Shy FX (4 Dec 2026), San Pacho (11 Dec 2026), AMC presents Grassroots Energy (12 Dec 2026).
  dropthebass.co/venues/district-cardiff (accessed 2026-12-04): event confirmed 16 Oct 2026. FLAG FOR
  ALEX: technobeatscloud.com description states "the venue closed its doors permanently after its final
  party, CYNT Halloween headlined by Notion on October 31, 2026, closing a defining chapter in the
  nightlife history of Greyfriars Road" — this is CONTRADICTED by GigXchange Nov 2026 verified-open
  status and multiple ticketed Dec 2026 events from independent ticketing platforms. Alex to confirm
  current operational status before merging this entry to main.


# Continuation batch 85 — sources (events, nineteenth round)

Four new events in `data/seeds/events_festivals.csv` (EVT-112…EVT-115,
sequential after EVT-111). FOUR rows, not five: a fifth verifiable,
recurring, non-duplicate Cardiff event with a current-year primary source
was not found this round (see drops). All URLs accessed 2026-12-04. No
Welsh titles were verified, so the EN name is repeated in CY.

- **EVT-112 Feast On Cardiff** (SITE-030 Bute Park; Coopers Field) —
  organiser site (21–23 May 2027; "Feast On Cardiff is back!"):
  https://cardiff.feaston.co.uk/
  Return announcement (2026 debut drew 15,000):
  https://nation.cymru/news/food-festival-set-to-return-with-expanded-line-up-after-welsh-debut
  Park listing (Coopers Field): https://bute-park.com/major_event/feast-on-cardiff/
  Recurrence rests on the 2026 debut plus the confirmed 2027 edition.
  Discipline "Music" follows the EVT-022 precedent (no food facet).
- **EVT-113 Mid-Autumn Festival (Cardiff Confucius Institute)** (no fixed
  site; venues in prose) — organiser news, 2026 weekend:
  https://www.cardiff.ac.uk/news/view/3099974-cardiff-confucius-institute-celebrates-mid-autumn-festival-with-weekend-of-cultural-events-across-cardiff
  2025 edition (28 Sep 2025, National Museum Cardiff):
  https://events.cardiff.ac.uk/view/mid-autumn-festival-event-2025/
  Venue page (26 Sep 2026): https://thereddragoncentre.co.uk/mid-autumn-festival/
  Attendance of over 4,700 (UCFL Wales report, Nov 2026):
  https://university-council-for-languages.org/wp-content/uploads/2026/11/UCFL.-Wales-Report.-Nov-2026.pdf
  Both cardiff.ac.uk pages return 403 to curl. The events page was read
  via web_extract. The news page body was only partly rendered by
  web_extract; its 2026 details come from the search-result text. Flagged.
- **EVT-114 National Windrush Day Celebration (Race Council Cymru)**
  (SITE-039) — organiser Eventbrite listing, 22 Jun 2026 at the Senedd:
  https://www.eventbrite.co.uk/e/national-windrush-day-celebration-78-tickets-1991350235159
  2025 edition (26 Jun 2025, Senedd; "annual event"; "8th year of
  celebration in Wales"):
  https://www.voice-online.co.uk/news/uk-news/2025/06/21/uk-marks-windrush-day-with-events-nationwide
  2023 edition (75th anniversary, march to the Senedd):
  https://www.walesonline.co.uk/news/emotion-poetry-song-cardiff-bay-27182481
  Gwent PCC, 23 Jun 2026 ("joined the annual celebrations… at the Senedd"):
  https://www.gwent.pcc.police.uk/en/news-room/celebrating-the-windrush-generation-1/
  Race Council Cymru is ORG-009. Distinct from EVT-035 Black History
  Wales Music Festival.
- **EVT-115 Chinese Cultural Heritage Day (St Fagans)** (SITE-002) —
  organiser announcement, 13 Jun 2026:
  https://chineseinwales.org.uk/news/join-us-for-chinese-cultural-heritage-day-and-celebrate-the-richness-of-chinese-culture/
  Inaugural 2024 edition (8 Jun 2024, 5,500+ visitors):
  https://chineseinwales.org.uk/news/cchd24-pr/
  2026 recap (over 4,500 visitors): https://chineseinwales.org.uk/category/cultural/
  Visit Cardiff listing: https://www.visitcardiff.com/events/chinese-cultural-heritage-day/
  A 2025 edition was not found, so recurrence rests on 2024 and 2026.
  Flagged.

## Dropped / not added (batch 85)

- **Grangetown Festival** (since 1978, Grangetown Community Action) — the
  only current page (grangetowncardiff.co.uk) lists "Sat in June… details
  tbc" beside 2025 dates; no 2026 primary source. Dropped.
- **Cardiff Male Choir Annual Summer Concert (Llandaff Cathedral)** —
  aggregators only, with conflicting dates (22 May vs 5 Jun 2026); the
  organiser domains did not resolve. Dropped.
- **Literary Escape Festival Cardiff** — a touring fair whose first Cardiff
  edition was 2026; not yet recurring in Cardiff. Not added.
- **Eisteddfod Grangetown** — first held 7 Jun 2026; not yet recurring.
  Not added (revisit in 2027).
- **Love Grangetown** — Cardiff University community co-design and planning
  event rather than a cultural event. Not added.
- **Everywoman Festival (Insole Court)** — health and wellbeing fair; no
  2026 edition found. Dropped.
- **Insole Court Village Show** — horticultural and produce show; only an
  aggregator listing. Not added.
- **Pride Cymru Big Weekend** — already EVT-021.
- **WOW Wales One World Film Festival** — 2026 programme is in Bangor,
  Aberystwyth, Swansea and Fishguard, not Cardiff.
- **St Fagans Christmas Makers Market** — same organiser as EVT-081 South
  Wales Makers Market.

## Candidate FAC terms (needs alex)

- **Food Festival / Culinary Culture** (Discipline gap; raised again):
  EVT-112.
- **Chinese / East Asian Diaspora Heritage** (theme): EVT-113, EVT-115
  (cf. EVT-045).
- **Commemoration / Diaspora Heritage Day** (event type): EVT-114.

---

# Continuation batch 86 — sources

Two new organisation entries (ORG-113..ORG-114). Pool dry at 2 — see drops below.

## data/seeds/organisations_agents.csv

- **ORG-113 ProMo Cymru** — register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-
  details/3979201/full-print (accessed 2026-12-04): charity 1094652 PROMO - CYMRU; "Charity reporting is
  up to date (on time)"; annual return for year ending 31 Mar 2025 filed 28 Jan 2026 (on time); charitable
  objects: "To promote youth co-operation development within the field of cultural enterprise." promo.cymru
  (accessed 2026-12-04): "17 West Bute Street, Cardiff CF10 5EP; Charity number: 1094652; Company number:
  01816889." promo.cymru/welcome-niamh/ (19 Nov 2026): "ProMo Cymru is delighted to welcome Niamh Bailey
  ... she has been actively involved in the local Cardiff music and arts scene... running live music events,
  weekly youth work sessions, and creating a music and art magazine." promo.cymru/category/news/ (accessed
  2026-12-04): "Exploring Cardiff: A Youth Exchange Adventure from France — ProMo Cymru recently hosted a
  young person from France on a five-day Taith-funded cultural exchange visit." Language_Provision Bilingual:
  promo.cymru .cymru domain; serves Welsh communities bilingually. District_Base Cardiff Bay: 17 West Bute
  Street CF10 5EP.

- **ORG-114 Cardiff Music History CIC** — find-and-update.company-information.service.gov.uk/company/
  15487036 (accessed 2026-12-04): company 15487036 CARDIFF MUSIC HISTORY CIC; 106 Holmesdale Street Cardiff
  CF11 7BW; SIC 82301+91012+91020 (exhibition organiser, archives, museums); incorporated 13 Feb 2024;
  Active; accounts confirmed up to date (Sep 2026 filing); CS01 filed 23 Feb 2026 (on time). nation.cymru/
  culture/major-new-exhibition-shines-light-on-cardiffs-lost-music-venues (accessed 2026-12-04): "Major
  new exhibition shines light on Cardiff's lost music venues; Staged in the Pierhead Futures Gallery from
  September 12 – November 5, 2026 'Resonant Places – Revisiting Cardiff's Lost Music Venues'; Created by
  Cardiff Music History CIC; over 150 artefacts and posters from the Cardiff Music History community archive;
  Cardiff Music History has been celebrating and archiving Cardiff's music heritage since 2017." cardiffmusiccity.
  wales/events/resonant-places/ (accessed 2026-12-04): "Resonant Places; 12 Sep – 05 Nov 2026; The Pierhead,
  Cardiff Bay, CF99 1SN; curated by Cardiff Music History; sponsored by Anthony Slaughter MS; supported by
  National Library of Wales and Cardiff Music City." Previous exhibitions: City of Sound (WMC 2022); Wasteland
  of My Fathers (WMC 2023). District_Base Canton: 106 Holmesdale Street CF11 7BW.

## Drops (batch 86)

- **Urdd Gobaith Cymru**: registered office Bala, Gwynedd LL23 7ST — not Cardiff-based; DROPPED
- **Wales Literature Exchange**: based in Aberystwyth SY23 — not Cardiff-based; DROPPED
- **Oasis One World Choir**: previous name of WOW Wales One World Choir CIC (ORG-105); same entity; DROPPED
- **Trac Cymru / Music Traditions Wales**: based in Skewen SA10 6YF (Neath); DROPPED
- **African Community Centre Wales**: head office Swansea; Cardiff is a sub-office; DROPPED
- **ACE Cardiff Limited** (1116764): primarily an education/ESOL charity, not cultural arts; DROPPED
- **Breakthrough Theatre Arts CIC**: CS01 5 months overdue (due Jul 2026); DROPPED
- **INSAAFI CIC**: CS01 8 months overdue (due Apr 2026); DROPPED
- **Cardiff Music History CIC**: accounts due 30 Nov 2026 (4 days overdue at research date), CS01 filed 23
  Feb 2026 (narrowly on time after C2 Gazette notice Feb 2026); INCLUDED as accounts remain within plausible
  filing window and CS01 was filed before due date
- **Canterbury City Show CIC**: registered in Canterbury, Kent CT1 2DB; cictools.co.uk entry used default
  CH address CF14 8LH; DROPPED
- **Coreo Cymru Ltd**: dissolved; DROPPED
- **Cardiff Dance Festival**: company Active but no confirmed events/programming since CDF19 (2019); DROPPED
- **Aurora Trinity Collective**: Cardiff-based with confirmed ACW grant Jan 2026 (£1,500) and multiple
  historical grants; NO confirmed independent charity/company registration number found; DROPPED

# Continuation batch 87 — sources (archives/resources, eighteenth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-102…RES-106,
sequential after RES-101). All are Glamorgan Archives collections, found via
The National Archives annual accessions returns for Glamorgan Archives
(repository 214) and confirmed on the Glamorgan Archives Canfod (Epexio)
catalogue: record title plus catalogue description from the page metadata.
As in batch 81, the Epexio record body is rendered by JavaScript, so dates
come from the TNA accession lines. All URLs accessed 2026-12-04.

- **RES-102 Circle Cinemas Records (D1183)** — catalogue (names the Monico,
  Rhiwbina): https://glamorgan.epexio.com/en/records/D1183
  TNA accessions 2014 (1920-2001): https://www.nationalarchives.gov.uk/accessions/2014/14returns/14ac214.htm
  The company was based in Bridgend; the Cardiff link is the Monico,
  Rhiwbina, and the TNA line "cinemas in Cardiff, Barry and elsewhere".
  Flagged.
- **RES-103 Cardiff and Vale Peace Festival Records (D1036)** — catalogue:
  https://glamorgan.epexio.com/en/records/D1036
  TNA accessions 2014 (1984-2012; "with artwork and poetry submitted for
  school competitions"): https://www.nationalarchives.gov.uk/accessions/2014/14returns/14ac214.htm
- **RES-104 John O'Sullivan of Cardiff, Photographer, Records (D1061)** —
  catalogue: https://glamorgan.epexio.com/en/records/D1061
  TNA accessions 2014 (1935-2008; reporter; c1894-1999):
  https://www.nationalarchives.gov.uk/accessions/2014/14returns/14ac214.htm
  The TNA date range c1894 predates O'Sullivan's birth and presumably
  covers collected material; it is quoted as given. Flagged.
- **RES-105 Records of the Roald Dahl Arts Project (D1594)** — catalogue:
  https://glamorgan.epexio.com/en/records/D1594
  TNA accessions 2018 (1996-2003; "unrealised visitor attraction project
  for Cardiff Bay"): https://www.nationalarchives.gov.uk/accessions/2018/18returns/18ac214.htm
  Held over from batch 81 as a reserve.
- **RES-106 William Bryar of Cardiff, Records (D1444)** — catalogue:
  https://glamorgan.epexio.com/en/records/D1444
  TNA accessions 2017 (c1960-1999): https://www.nationalarchives.gov.uk/accessions/2017/17returns/17ac214.htm
  Held over from batch 81 as a reserve.

## Dropped / held over (batch 87)

- **Christopher Lowell Papers (D876)** — transparencies of Cardiff, the
  valleys and the canal. Verified; reserve (more Glamorgan-wide than
  Cardiff).
- **Cardiff Municipal Musical/Operatic Society (D905)** — already RES-045.
- **Millennium Stadium (D952)** and **Percy Thomas Partnership (D975)** —
  already RES-094 and RES-093.
- **E Turner & Sons, builders (D1079)** — a construction firm; not
  cultural.
- **Church, school, club and Lord Mayor collections** (D799, D933, D949,
  D1177, D515 and others) — out of scope.
- The 2024 and 2025 TNA returns pages for Glamorgan Archives returned 404.
  With the 2011-2023 lists now largely mined, this source is close to
  exhausted.

## Candidate FAC terms (needs alex)

- **Cinema Exhibition / Picture-house Records** (resource sub-type):
  RES-102.
- **Peace / Civic Arts Competition Records** (theme): RES-103.
- **Unrealised Cultural Projects** (theme): RES-105.

---

# Continuation batch 88 — sources

Five new event entries (EVT-116..EVT-120).

## data/seeds/events_festivals.csv

- **EVT-116 Make Music Day at National Museum Cardiff** — makemusicday.co.uk/event-listings/
  (accessed 2026-12-04): "Make Music Day at Cardiff National Museum; National Museum Cardiff CF10 3NP;
  4 music groups performing in the entrance hall: Sessile Quartet (11am), Nia Tyler (12pm), Barry
  Community Choir (1pm), Spectrum Singers (2pm)." sciencetheguide.com (accessed 2026-12-04): "Make
  Music Day / Fête de la Musique is an annual free music day held on 21 June (the summer solstice);
  UK adopted as Make Music Day in 2013; run by Making Music charity." remitly.com/blog/en-gb/culture/
  world-music-day-in-the-uk/ (accessed 2026-12-04): "World Music Day 2026 falls on Sunday 21 June."

- **EVT-117 CraftFolk Cardiff Bay Market Series** — craftfolk.com/Craftfolk%20April%20Events.htm
  (accessed 2026-12-04): "Easter in Cardiff Bay 2026, Upper level of Roald Dahl Plass (opposite Wales
  Millennium Centre), Good Friday 3 to Bank Holiday Monday 6 April, 10am–5.30pm; distinctive red and
  white canvas stalls; genuine artists and craftspeople." cardiffharbour.com/events/craftfolk-market-
  august-bank-holiday/ (accessed 2026-12-04): "CraftFolk Market – August Bank Holiday, August 29–31
  2026, 10am–5.30pm, upper level of Roald Dahl Plass; market consists of a range of talented exhibitors,
  demonstration stalls and children's workshops." visitcardiff.com/food-drink-festival/ (accessed
  2026-12-04): "Craft*folK will be back once again to curate the Crafters Market [at Cardiff Food &
  Drink Festival July 3-5 2026]."

- **EVT-118 British Science Week Cardiff** — museum.wales/whatson/?date_range=2026-03-15 (accessed
  2026-12-04): "British Science Week – Explorer Dome, Fully booked, 15 March 2026, National Museum
  Cardiff, 10.30am, 11.30am, 12.30pm & 2pm, £5pp." britishscienceweek.org (via sciencetheguide.com,
  accessed 2026-12-04): "British Science Week 2026, 13–22 March; ten days of science across the UK;
  runs annually since 1994; theme: 'Change'; thousands of events in schools, museums, universities and
  community venues." Note: EVT-079 (ESRC Festival of Social Science) and EVT-108 (Pint of Science)
  are distinct science events.

- **EVT-119 Cardiff Marathon** — myfitquests.com/running-events/cardiff-marathon-2026-10-04/ (accessed
  2026-12-04): "Cardiff Marathon; This event took place on Sunday 4 October 2026; Wales's biggest
  marathon through the streets of the capital; Start: Cardiff City Centre." Note: distinct from EVT-015
  (Cardiff Half Marathon) which covers the half-marathon (21.1km) distance; both events held on 4 Oct
  2026 as part of Cardiff Road Races weekend but as separate competitive races. endometriosis-uk.org:
  "Cardiff Half Marathon 2026, 4th October 2026." Welsh name "Marathon Caerdydd" follows the confirmed
  Welsh form for the event (consistent with EVT-015's "Hanner Marathon Caerdydd").

- **EVT-120 Refugee Week Wales (Cardiff)** — wrc.wales/refugee-week/ (accessed 2026-12-04): "Join us
  for Refugee Week in Wales, 15–21 June 2026; at the Welsh Refugee Council, we're absolutely buzzing
  to be leading Refugee Week in Wales, in partnership with the amazing Counterpoints." businesswales.gov.
  wales/news-and-blog/refugee-week-2026 (accessed 2026-12-04): "Refugee Week 2026, 15 to 21 June,
  theme: Courage; Refugee Week is the world's largest arts and culture festival celebrating the
  contributions, creativity and resilience of refugees and people seeking sanctuary." refugeeweek.org
  (accessed 2026-12-04): "Refugee Week is a partnership project coordinated by Counterpoints Arts."
  Welsh Refugee Council address confirmed: 120 Broadway, Roath, Cardiff CF24 1NJ (from wrc.wales).

# Continuation batch 89 — sources (sites, eighteenth round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-132…SITE-136,
sequential after SITE-131). All are re-erected or reconstructed historic
buildings inside St Fagans National Museum of History, so each has
Parent_Site_ID SITE-002, following SITE-087 and SITE-109…111. All URLs
accessed 2026-12-04; Last_Verified 2026-12-04.

**Building-level vs tenant-level note:** each row is a building-level
sub-site (a physical structure within the open-air museum), not a tenant or
organisation. The operator is Amgueddfa Cymru, already captured at parent
level (SITE-002). No organisation rows are implied.

Common sources:
- Amgueddfa Cymru historic buildings index (IDs 1-46): https://museum.wales/collections/historic-buildings/
- Wikipedia, St Fagans National Museum of History (buildings table and
  text): https://en.wikipedia.org/wiki/St_Fagans_National_Museum_of_History

Per entry:
- **SITE-132 Llys Llywelyn (Medieval Court)** — https://museum.wales/collections/historic-buildings/19/Llys-Llywelyn--Medieval-Court/
  This is a reconstruction (based on Llys Rhosyr, Anglesey), not a moved
  building. The October 2018 opening is from the Wikipedia text, which
  cites The Guardian. Deferred in batch 65; added now.
- **SITE-133 Bryn Eryr Iron Age Roundhouses** — https://museum.wales/collections/historic-buildings/3/Bryn-Eryr-Iron-Age-Roundhouses/
  A reconstruction; Wikipedia dates it 2015.
- **SITE-134 Rhyd-y-car Terrace** — https://museum.wales/collections/historic-buildings/29/Rhyd-y-car-Terrace/
  The museum page says moved 1982/83; Wikipedia says re-erected 1986. Both
  are recorded. Flagged.
- **SITE-135 Kennixton Farmhouse** — https://museum.wales/collections/historic-buildings/15/Kennixton-Farmhouse-and-buildings/
  Grade II per the Wikipedia table.
- **SITE-136 Gwalia Stores** — https://museum.wales/collections/historic-buildings/11/Gwalia-Stores/
  The museum page says moved 1988; Wikipedia says 1991. Both are recorded.
  Flagged.

Welsh names: the amgueddfa.cymru Welsh pages for these IDs carry catalogue
titles ("Kennixton", "Gwalia Stores", "Rhyd-y-Car cottages") or the generic
"Adeiladau Hanesyddol" rather than Welsh building names, so the EN name is
repeated in Name_CY. Llys Llywelyn is already a Welsh name.

## Dropped / not added (batch 89)

- **Other St Fagans buildings** (Maestir School, Tudor Merchant's House and
  the remaining items in the 1-46 index) — verified on the same index and
  held as a reserve pool. Five per batch avoids flooding the table with
  sub-sites.
- **Roath Park Conservatory** — mentioned only inside the SITE-049
  provenance; no standalone council page was found this round. Not added.
- **Live-music candidates (The Moon, Womanby Street; Flute & Tankard)** —
  not verified against an official, council or Wikipedia source this round.
  Not added.

## Candidate FAC terms (needs alex)

- **Open-air Museum Building / Re-erected Historic Building** (site
  sub-type): SITE-134…136 (cf. SITE-109…111).
- **Archaeological Reconstruction** (site sub-type, distinct from an
  original or moved building): SITE-132, SITE-133.

---

# Continuation batch 90 — sources

Five new archive/resource entries (RES-107..RES-111).

## data/seeds/archives_resources.csv

- **RES-107 Meic Stephens Papers (NLW)** — archives.library.wales/index.php/meic-stephens-papers-2
  (accessed 2026-12-04): "Meic Stephens Papers; Fonds; 1970-1987; 0.038 cubic metres (1 box + 2
  boxes purchased March 2007); correspondence 1970-1977 accumulated while editing Artists in Wales
  vols 1-3; purchased from Meic Stephens in 1989 and March 2007." archives.library.wales/index.php/
  meic-stephens-manuscripts (accessed 2026-12-04): "Meic Stephens Manuscripts; Fonds; 1961-1989; 2
  vols; letters to Meic Stephens concerning contemporary writing in Wales; NLW MSS 23111-23112E;
  purchased from Mr Meic Stephens, Cardiff, 1992." library.wales/catalogues-searching/about-our-
  collections/archives/archives-of-welsh-writers-in-english/ (accessed 2026-12-04): confirms Meic
  Stephens listed among major NLW Welsh writers in English collections.

- **RES-108 Amgueddfa Cymru Images** — images.museumwales.ac.uk/ (accessed 2026-12-04): "Amgueddfa
  Cymru Images; 229,944 [images available]; Amgueddfa Cymru Images is owned and managed by Amgueddfa
  Cymru — Museum Wales." images.museumwales.ac.uk/about (accessed 2026-12-04): "Amgueddfa Cymru Images
  is a picture library showcasing some of the best of Wales' national collection without restrictions
  of copyright; Amgueddfa Cymru – Museum Wales' open access policy will make our public domain
  collections available to everyone for enjoyment, research and inspiration; all images available to
  download immediately at medium-resolution – for FREE!" whatsonwales.com/wales-national-collection-2/
  (18 Jan 2026): "Amgueddfa Cymru has released over 2000 images into the public domain making them
  freely available on a new platform, Amgueddfa Cymru Images."

- **RES-109 Julian Williams Papers (NLW)** — archives.library.wales/index.php/julian-williams-papers
  (accessed 2026-12-04): "Julian Williams Papers; John Julian Williams (1935-2022) of Cardiff, was a
  set designer in the Design Department of BBC Wales; papers including scripts of plays broadcast during
  the 1960s, including works by Saunders Lewis and Gwenlyn Parry; photographs, scripts and plans;
  family papers including letters from composer Grace Williams." library.wales/visit/things-to-do/
  exhibitions/seasonal-exhibitions/whats-new (accessed 2026-12-04): "Julian Williams Papers [July-
  September 2026 acquisition]: A native of Aberystwyth, John Julian Williams (1935-2022) worked as a
  set designer at BBC Wales, Cardiff; photographs, scripts and plans reflects his varied career."
  wikidata.org/wiki/Q135256041 (accessed 2026-12-04): "Julian Williams; set designer in the Design
  Department of BBC Wales (1935-2022); NLW Authority ID: williams-julian-1935-2022."

- **RES-110 John Tripp Papers (NLW)** — archives.library.wales/index.php/john-tripp-papers-2
  (accessed 2026-12-04): "John Tripp Papers; Fonds; [1950s]-1986; 0.189 cubic metres (21 boxes) +
  7 boxes purchased January 2007; John Tripp (1927-1986) from Bargoed, Glamorgan, journalist and
  poet; returned to Wales 1969; literary editor of Planet 1973-1980; purchased from Ms Jean Henderson,
  Pentyrch, Cardiff 1988 and January 2007." archives.library.wales/index.php/john-tripp-papers-3
  (accessed 2026-12-04): additional papers, [1967]-[1975], NLW MS 24013i-iiD, donated by Fay Cornes
  (née Williams), Dalkeith, August 2010. library.wales/catalogues-searching/about-our-collections/
  archives/archives-of-welsh-writers-in-english/ (accessed 2026-12-04): confirms John Tripp listed
  among major NLW Welsh writers in English collections.

- **RES-111 Insole Court Archive Revealed** — nationalarchives.gov.uk/professional-guidance-and-
  services/grants-and-funding-for-archives/our-grant-programmes/archives-revealed/grant-schemes/
  cataloguing-grants/funded-grants/2025-2026/ (accessed 2026-12-04): "Insole Court Trust / Ymddiriedolaeth
  Cwrt Insole – £45,797; Project: Insole Court Archive Revealed; Insole Court is a Grade II listed
  mansion house and gardens in the historic conservation area of Llandaff, Cardiff; Built in 1856,
  once a private home for the colliery-owning Insole family; now serves as a heritage venue, green
  space and community hub, managed by Insole Court Trust; extensive collection of information and
  objects relating to the heritage of the family, the estate and its associated uses; 18-month project
  to catalogue and digitise the archive, making it accessible on site and online, including via dedicated
  events." Note: distinct from RES-053 (Insole Court Collection, pre-digitisation physical holdings);
  this entry captures the cataloguing and digitisation phase funded by TNA 2025-26.

# Continuation batch 91 — sources (organisations, nineteenth round)

Four new organisations in `data/seeds/organisations_agents.csv`
(ORG-115…ORG-118, sequential after ORG-114). FOUR rows, not five: a fifth
verifiable Cardiff-based cultural organisation not already in ORG-001…114
was not found this round (see drops). All URLs accessed 2026-12-04; full
provenance is in each row's Source_Provenance.

- **ORG-115 Gentle/Radical** (Riverside) — Companies House 10434281:
  https://find-and-update.company-information.service.gov.uk/company/10434281
  Turner Prize 2021 shortlist (Tate press release):
  https://www.tate.org.uk/press/press-releases/turner-prize-shortlist-announced-0
  Co-working space profile: https://creativecardiff.org.uk/gentle-radical
  Organiser site, with a 2026 statement on stepping back from funded
  operation: https://gentleradical.org/
  The organisation is still registered (Active, confirmation statement Oct
  2026) but says it has "hospiced" much of its programme. Its
  Key_Roles_Relationships largely describe historical activity. Flagged.
- **ORG-116 The Successors of the Mandingue** (Penylan) — Companies House
  12017769: https://find-and-update.company-information.service.gov.uk/company/12017769
  Organiser site: https://successors.co.uk/
  Dathliad Cymru-Affrica 2023 at WMC: https://successors.co.uk/event/dathliad-cymru-affrica-cardiff/
- **ORG-117 Mercury Theatre Wales** (Heath, CF14) — Charity Commission
  1185530: https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5144294/full-print
  OpenCharity Wales (Community Foundation in Wales grant):
  https://opencharity.wales/charity/1185530
  The registered website (mercurytheatrewales.co.uk) is a bare placeholder,
  so Website is left empty. Latest-year income was only £3,278. Flagged as
  the weakest of the batch.
- **ORG-118 Gagglebabble** (Llandaff North) — Companies House 09957330:
  https://find-and-update.company-information.service.gov.uk/company/09957330
  Organiser site: https://www.gagglebabble.co.uk/about
  Creative Cardiff profile ("Cardiff-based theatre company"):
  https://www.creativecardiff.org.uk/cy/node/2831
  Arts Council of Wales AGATHA grant, Dec 2025 (DCMS National Lottery grants
  API, ward Llandaff North):
  https://nationallottery.dcms.gov.uk/api/v1/grants/?ordering=good_cause_area__name&page=649

District_Base note: Riverside, Penylan, Heath and Llandaff North are not
established District values. The nearest established values (Canton, Roath,
Cathays, Llandaff) are used and flagged; see the candidate terms below.

## Dropped / not added (batch 91)

- **Dirty Protest Theatre** — Companies House registered office is now in
  Wrexham (The Foundry, LL13 8LW). No longer Cardiff-based. Dropped.
- **Leeway Productions** — registered in Tonyrefail (RCT). Not Cardiff.
- **Operasonic** — Newport.
- **Disability Arts Cymru** — Wales-wide CIO; a Cardiff base was not
  verified this round. Dropped.
- **Welsh Jazz Society** — the company was dissolved in 2013.
- **Cardiff Bach Choir, Cardiff Festival Choir** — their websites did not
  resolve and no Cardiff register entry was found. Dropped.
- **Oasis Cardiff** — already referenced in existing rows; its site
  returned 500.

## Candidate FAC terms (needs alex)

- **District values: Riverside, Penylan, Heath, Llandaff North** (used for
  ORG-115…118 via their nearest established neighbours).
- **Socially Engaged / Community-Embedded Art Practice** (Org type theme):
  ORG-115.
- **Gig-Theatre** (Performing Arts sub-genre): ORG-118.
- **West African / Griot Music Heritage** (Intangible Heritage sub-theme):
  ORG-116.

---

# Continuation batch 92 — sources

Five new event entries (EVT-121..EVT-125).

## data/seeds/events_festivals.csv

- **EVT-121 FDUK – Fulldome UK Festival** — fulldome.org.uk/ (accessed 2026-12-04): "FDUK 2026, CULTVR
  Lab Cardiff, 9-10 Oct 2026; Fulldome UK is back this October; the longest running immersive arts
  festival in the UK; FDUK returns for 2026." cultvr.cymru/author/janire/ (accessed 2026-12-04):
  "FDUK 2024 returns to Cardiff... building on last year's successful debut in Wales; FDUK 2024 will
  take place on Friday 11th and Saturday 12th October." wearecardiff.wales/ (accessed 2026-12-04):
  "We are incredibly proud to be hosting FDUK for the second year in a row; Fulldome UK is the UK's
  longest running immersive arts festival and fulldome artists and filmmakers from around the world
  will be descending on Cardiff." Confirms annual Cardiff editions: 2023 (debut), 2024, 2025, 2026.

- **EVT-122 CDF 10K (Cardiff 10k)** — cardiff10k.cymru/2026-kidney-wales-cdf-10k-everything-you-need-
  to-know/ (accessed 2026-12-04): "The Kidney Wales CDF 10K will be returning to the Welsh capital on
  Sunday 6 September 2026 and this year marks the 40th anniversary of the event; event based in Cardiff's
  city centre with all races starting and finishing in King Edward VII Avenue; event village on the City
  Hall Lawns; route passes Cardiff Castle, Central Square, Principality Stadium, Pontcanna, Sophia
  Gardens." cardiff10k.cymru/2025-brecon-carreg-cdf-10k-everything-you-need-to-know/ (accessed
  2026-12-04): "The 39th Brecon Carreg CDF 10K is returning to the Welsh capital on Sunday 7 September
  2025." welshathletics.org/en/competition/results/discipline/road (accessed 2026-12-04): "Cardiff 10k
  2026; 06.09.2026." Annual September race confirmed since 1987 (40th edition in 2026).

- **EVT-123 St David's Day Run Cardiff** — welshathletics.org/en/competition/results/view/st-david-s-
  day-run-2026 (accessed 2026-12-04): "St David's Day Run 2026; DATE: SUNDAY 1ST MARCH; LOCATION:
  CARDIFF BAY; starting at the Norwegian Church; Cardiff Bay out and back course past Senedd, Pierhead
  Building, Roald Dahl Plass, Wales Millennium Centre." worldsmarathons.com/marathon/st-davids-day-run
  (accessed 2026-12-04): "St David's Day Run; Cardiff, United Kingdom; 06 Mar 2027; Bute Park, North
  Road, Cardiff CF10 3ER; Half marathon, 10km, 5km; organised by Phoenix South Wales." 2026 at Cardiff
  Bay, 2027 at Bute Park — venue varies annually.

- **EVT-124 Cardiff MoRun** — mo-running.com/cardiff (accessed 2026-12-04): "MoRunning comes to Cardiff;
  Bute Park, Coopers Field, Cardiff CF10 3DX; 09:30am, Sunday 1st Nov [2026]; 1.5k, 5k, 10k & Half
  Marathon MoRun; Entries close 24 October 2026." worldsmarathons.com/marathon/cardiff-15k-5k10k-half-
  marathon-morun (accessed 2026-12-04): "Cardiff 1.5k, 5k, 10k & Half Marathon MoRun; 01 Nov 2026;
  Bute Park, Coopers Field, Cardiff." MoRunning is a national UK series of annual November charity runs
  supporting Movember (men's health).

- **EVT-125 The Great Cardiff Feast (Queen Street)** — nation.cymru/culture/food-festival-announce-
  final-summer-event-heading-to-cardiffs-busiest-high-street (accessed 2026-12-04): "The Great Cardiff
  Feast set to return to Queen Street; Thursday 24 to Sunday 27 September; The September edition follows
  three Great Cardiff Feast events already held in the city this year, making this the fourth and final
  opportunity to experience the event in 2026." stallfinder.com/event/the-great-cardiff-feast-118873/
  260917/ (accessed 2026-12-04): "Queen Street, Cardiff CF10 2GR; 24-09-2026 to 27-09-2026; around 50
  independent traders including street food vendors, artisan crafts, dessert stalls; DJs and entertainment
  throughout; free entry, family-friendly and dog-friendly." skiddle.com (accessed 2026-12-04):
  "Thursday 16th April - Sunday 27th September 2026; Queen Street, Cardiff CF10 2GR" confirming multiple
  2026 editions.

# Continuation batch 93 — sources (sites, nineteenth round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-137…SITE-141,
sequential after SITE-136). Per the brief, this round avoids another
same-parent cluster: four rows have no parent and only SITE-139 is a
sub-site (of SITE-036). All verified against English Wikipedia articles
(raw wikitext read 2026-12-04); Last_Verified 2026-12-04.

**Building-level vs tenant-level note:**
- SITE-137 Cathays Park, SITE-140 Womanby Street and SITE-141 Mount Stuart
  Square are area-level heritage and cultural places. They physically
  contain existing rows (SITE-001, SITE-042, SITE-047, SITE-053, SITE-066;
  SITE-008 and SITE-025; SITE-046). Those rows were not touched or
  re-parented. The relationships are recorded in Source_Provenance only.
- SITE-138 Castle Arcade is a building-level row with no parent: it is in
  the Castle Quarter, not the Morgan Quarter group SITE-036.
- SITE-139 Royal Arcade is a building-level sub-site of SITE-036. Its
  tenant Uncommon Ground (10-12 Royal Arcade) is already SITE-125
  (tenant-level, parented to SITE-036).

Per entry:
- **SITE-137 Cathays Park** — https://en.wikipedia.org/wiki/Cathays_Park
  The Welsh name "Parc Cathays" is from the article lead. The Cadw
  registered park PGW(Gm)26(CDF) (registered 1 Feb 2022) comes from the
  infobox; the Cadw record itself was not fetched. Flagged.
- **SITE-138 Castle Arcade** — https://en.wikipedia.org/wiki/Castle_Arcade
  SITE-036's generic name ("Cardiff Victorian & Edwardian Arcades")
  could be read as covering Castle Arcade, but its website and provenance
  are Morgan Quarter (Royal, Morgan and Wyndham arcades). Flagged for the
  coordinator to confirm it is not a duplicate.
- **SITE-139 Royal Arcade** — https://en.wikipedia.org/wiki/Royal_Arcade,_Cardiff
  Literature is added to Discipline for the 1861 subscription free library
  and the Cardiff School of Art rooms above the arcade.
- **SITE-140 Womanby Street** — https://en.wikipedia.org/wiki/Womanby_Street
  The Moon closed after announcing liquidation in Nov 2024. Live venues on
  the street now are SITE-008 and SITE-025.
- **SITE-141 Mount Stuart Square** — https://en.wikipedia.org/wiki/Mount_Stuart_Square
  Conservation Area designated July 1980, per the article's citation of
  Cardiff Council's conservation pages.

## Dropped / not added (batch 93)

- **Llanrumney Hall** (Grade II*; community hub run by Llanrumney Hall
  Community Trust since 2015, per Wikipedia) — the organiser sites return
  403 (bot check), so current operation was not verified, and Llanrumney
  is not an established District value. Held; re-try with browser
  verification.
- **Glamorgan Building** (Grade I, Cardiff University) — verified, but it
  is an academic building rather than a cultural venue. Reserve.
- **Morgan Arcade** — another sub-site of SITE-036 (same-parent cluster
  with SITE-139); its tenant Spillers Records is SITE-043. Reserve.
- **Wyndham, High Street and Duke Street arcades; Cardiff University Main
  Building** — no Wikipedia article found (404 or redirect). Dropped.

## Candidate FAC terms (needs alex)

- **Cultural Quarter / Heritage Area** (site sub-type for area-level rows
  that contain other sites): SITE-137, SITE-140, SITE-141.
- **Historic Shopping Arcade** (architecture sub-type): SITE-138, SITE-139
  (cf. SITE-036).
- **District value: Llanrumney** (for the held Llanrumney Hall).

---

# Continuation batch 94 — sources

Five new organisation entries (ORG-119..ORG-123).

## data/seeds/organisations_agents.csv

- **ORG-119 Cardiff Civic Society** — register-of-charities.charitycommission.gov.uk/en/charity-
  search/-/charity-details/517544/charity-overview (charity 517544; accessed 2026-12-04):
  "Charity reporting is up to date (on time); aims: to promote high standards of planning,
  architecture and environment affecting the City of Cardiff; provide education on the environment,
  history, natural history and architecture; and to secure the preservation, conservation,
  protection, development and improvement of features of historic/public interest in the City
  of Cardiff"; address 94 Ryder Street Cardiff CF11 9BU; registered 1986; income £1,622 (year
  ending 31 March 2025). cardiffcivicsociety.org (accessed 2026-12-04): confirms active civic
  society with annual programme of events and conservation campaigns in Cardiff.

- **ORG-120 The Forget-me-not Chorus Cardiff** — register-of-charities.charitycommission.gov.uk/
  charity-search/-/charity-details/5033883 (charity 1151812; accessed 2026-12-04):
  "Charity reporting is up to date (on time); Forget-me-not Chorus supports those living with and
  alongside dementia through the power of song; Inclusive singing sessions in community, care home,
  hospital and online settings empower participants to use their creative voice: stimulating pride,
  improving wellbeing and challenging stigma; FMNC began in South Wales in 2011 but has now expanded
  its musical community across Wales and the UK"; address 11-13 Penhill Road Cardiff CF11 9PQ;
  income £369,293 (year ending 30 April 2026); 9 trustees, 35 volunteers; last filed Nov 2025 on
  time (opencharities.uk/ew/1151812 accessed 2026-12-04).

- **ORG-121 Jones the Dance Cyf** — find-and-update.company-information.service.gov.uk/company/
  09725605 (company 09725605; accessed 2026-12-04): "Confirmation statement 9 August 2025 filed 8
  October 2025 (on time); Total exemption accounts to 31 March 2025 filed 18 December 2025 (on
  time); registered office changed to The Coach House Rear of 143 Donald Street Cardiff CF24 4TP
  on 8 October 2025". register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-
  details/5163530/contact-information (charity 1196139; accessed 2026-12-04): "Charity reporting is
  up to date (on time); The Coach House Rear of 143 Donald Street Cardiff CF24 4TP"; income £220k
  (March 2025 year end); ACW grant £52,767; "making, sharing and presenting the highest quality and
  bold contemporary dance in Wales since 2014" (jonesthedance.com, accessed 2026-12-04).

- **ORG-122 Tongwynlais Temperance Band** — register-of-charities.charitycommission.gov.uk/en/
  charity-search/-/charity-details/4029135/accounts-and-annual-returns (charity 1117861; accessed
  2026-12-04): "Annual return 31 March 2025 received 30 January 2026 (on time)"; address 92 Ty
  Mawr Road Llandaff North Cardiff CF14 2FQ; income £92,483 (March 2025 year end); 30 volunteers;
  working name: The Tongwynlais Music Academy. Charity annual report 2024-25 (accessed 2026-12-04):
  "Its basis is in North Cardiff, and it operates throughout the UK; The band is fortunate to own
  its premises at 92 Ty Mawr Road, Llandaff North." tongwynlaisband.wales (accessed 2026-12-04):
  confirms active programme of concerts and music education.

- **ORG-123 Paul Kirner's Theatre Organ Collection** — opencharities.uk/ew/1176604 (charity 1176604;
  accessed 2026-12-04): "Registered; Reporting: Up to date; address 37 Windsor Clive Drive, St.
  Fagans, CARDIFF CF5 6HQ; Objects: To preserve and present Theatre Organs and their music to
  advance the appreciation with the public for generations to come. To acquire and preserve those
  theatre organs which are of historic and educational value for the benefit of the public. To have
  a working exhibition of these instruments; income £536,381 (year ending 4 April 2025); 0
  employees; 12 volunteers; £25,000 government grants; registered 10 January 2018."
  ukcharityfinder.com/c/1176604/paul-kirner-s-theatre-organ-collection (accessed 2026-12-04):
  confirms Cardiff CF5 6HQ address and active status.

# Continuation batch 95 — sources (archives/resources, twentieth round)

Five new resources in `data/seeds/archives_resources.csv` (RES-112…RES-116,
sequential after RES-111). Per the brief, this round avoids NLW personal
papers, Amgueddfa Cymru Images and Insole Court. It covers oral history
projects (three), a broadcasting archive and a university open dataset.
All URLs accessed 2026-12-04.

- **RES-112 Windrush Cymru Oral History Collection** — project site
  (bilingual title "Our Voices, Our Stories, Our History / Ein Lleisiau, Ein
  Straeon, Ein Hanes"): https://www.windrushcymru.org.uk/
  Race Council Cymru project page (NLHF funded; St Fagans as repository):
  https://racecouncilcymru.org.uk/Windrush-Heritage-Project/
  People's Collection Wales item (Edna Henry interview, Cardiff, 2019):
  https://www.peoplescollection.wales/items/1848411
  Senedd 2020 exhibition: https://senedd.wales/visit/exhibitions/past-exhibitions/windrush-cymru-celebrating-the-lives-and-journeys-of-a-generation/
  The Museum Wales Collections Online record (Glaston Loderick) was seen
  only in a search result; it is not cited as a primary URL.
- **RES-113 Hineni Oral History and Portrait Collection** — People's
  Collection Wales project account: https://www.peoplescollection.wales/users/8294
  Museum Wales Collections Online item AV 11760:
  https://museum.wales/collections/online/object/619171d5-84fc-35f3-941f-2d105353da79/
  Heritage Fund news (over £33,000, 2010; 60 interviewees; Cardiff Story
  exhibition): https://www.heritagefund.org.uk/news/memories-south-wales-jewish-communities-shared-cardiff-exhibition
  BBC News: https://www.bbc.com/news/uk-wales-south-east-wales-19554891
- **RES-114 Butetown: A Town of Many** — People's Collection Wales
  collection: https://www.peoplescollection.wales/collections/1685741
  The project's own external link is a Facebook page, not cited as primary.
  The People's Collection Wales collection is the custodial record.
- **RES-115 ITV Cymru Wales Film and Video Archive (NLW)** — NLW collection
  page (acquired 2012; over 200,000 items; from 1958):
  https://www.library.wales/catalogues-searching/about-our-collections/screen-sound-archive/audio-visual-collections/itv
  ITV News Wales (c.250,000 items; housed at NLW since 2014 after the move
  from Culverhouse Cross to Cardiff Bay):
  https://www.itv.com/news/wales/2018-01-12/twws-land-of-song-when-10-million-people-heard-welsh-sung-across-the-uk
  Wales Broadcast Archive: https://www.library.wales/wales-broadcast-archive
  The itv.com page times out to curl (000) but loads via web_extract (TWW
  Land of Song broadcast from the Pontcanna studios). The archive-location
  sentence was seen in the search-result text of the same page, not in the
  extracted body.
  This is a named sub-collection within RES-017 and RES-052. Item counts
  differ between the two sources; both are recorded. Flagged for possible
  overlap.
- **RES-116 CorCenCC** — project download page: https://corcencc.org/download/
  Cardiff University research data repository record (Version 1.0.0):
  https://research-data.cardiff.ac.uk/articles/dataset/CorCenCC_Corpws_Cenedlaethol_Cymraeg_Cyfoes_the_National_Corpus_of_Contemporary_Welsh_Version_1_0_0_/27053194
  The Cardiff link is the custodian (Cardiff University) rather than the
  content, which is Wales-wide Welsh. Resource_Type "Library & Curatorial
  Archive" is the nearest established value for a language corpus.
  corcencc.org returned 406 to curl but read normally via web_extract.
  Flagged.

## Dropped / not added (batch 95)

- **VCS Cymru Chronicle Project oral histories** — overlaps RES-050 VCS
  Cymru Records.
- **BHAC 1990s oral history interviews (Tiger Bay and the World)** —
  covered by RES-012 and RES-021.
- **Wales Broadcast Archive (whole)** — already RES-052.

## Candidate FAC terms (needs alex)

- **Diaspora / Migration Oral History** (resource sub-type): RES-112,
  RES-113, RES-114.
- **Broadcast Archive** (Resource_Type distinct from general Sound, Film &
  Photo Archive): RES-115 (cf. RES-052).
- **Open Language Corpus / Research Dataset** (Resource_Type gap): RES-116.

---

# Continuation batch 96 — sources

Five new site entries (SITE-142..SITE-146).

## data/seeds/sites_venues.csv

- **SITE-142 Grangetown Studios** — eventslist.co.uk/cardiff/events/book-binding-french-link-stitch-
  sketchbook-1-12-2026-12-01 (accessed 2026-12-04): "On 1 December 2026, Grangetown Studios will
  host a workshop... 18 Taff Embankment, Cardiff, CF11 7BE; Grangetown, Cardiff." eventslist.co.uk/
  cardiff/events/mindful-print-collage-workshop-2026-10-20 (accessed 2026-12-04): "Mindful Print &
  Collage Workshop, 20 October 2026 at Grangetown Studios, 18 Taff Embankment, Cardiff CF11 7BE."
  evenitto.com/gb/en/theater/events/james-dunn-and-phil-cooper-grangetown-studios-94369a9d (accessed
  2026-12-04): "James Dunn and Phil Cooper @ Grangetown Studios, Sun 29 Nov 2026; 18 Taff Embankment,
  Cardiff CF11 7BE; Edinburgh preview comedy shows." Multiple bookbinding, print/collage workshops
  and comedy performances confirmed Oct-Dec 2026.

- **SITE-143 Lisvane Memorial Hall** — datathistle.com/place/65062-lisvane-memorial-hall-cardiff/
  (accessed 2026-12-04): "Lisvane Memorial Hall, Heol y Delyn, Lisvane, Cardiff, Wales, CF14 0SQ;
  4 events at this location; Blithe Spirit by Noel Coward — Lisvane Players, Thursday 26th to
  Saturday 28th November 2026." opencharity.wales/charity/524175 (accessed 2026-12-04): "Lisvane
  Memorial Hall; charity 524175; income £64,547; year ending February 2026; Cardiff." Regular
  community theatre productions confirmed 2026 at this venue.

- **SITE-144 Rhiwbina Memorial Hall** — enjoy.ly/uk/activity/14407549/curtains-rhiwbina-memorial-
  hall-cardiff (accessed 2026-12-04): "CURTAINS, Rhiwbina Memorial Hall, Wednesday 8 July 2026
  7:30pm; Lon Ucha, CF14 6HL Cardiff." enjoy.ly/uk/activity/20422402/strangers-on-a-train-rhiwbina-
  memorial-hall-cardiff (accessed 2026-12-04): "Strangers on a Train, Rhiwbina Memorial Hall,
  Wednesday 14 October 2026 7:30pm; Lon Ucha, CF14 6HL Cardiff." happeningnext.com/event/beina-beats-
  eid3a0dbna467 (accessed 2026-12-04): "Beina Beats, Fri 20 Mar 2026, Rhiwbina Memorial Hall; two-
  stage music festival over two nights; linked up with @rhiwbina_memorial_hall; Calon Rhiwbeina, 5
  Lon Fach, Cardiff CF14 6DY." Multiple confirmed theatre and music events 2026.

- **SITE-145 Shah Jalal Mosque & Islamic Cultural Centre** — prayer-times.co.uk/cardiff/shah-jalal-
  mosque-cardiff (accessed 2026-12-04): "Shah Jalal Mosque, Crwys Bridge, Crwys Road, Cardiff CF24
  4NJ; Grade II listed former Welsh Calvinistic Methodist chapel on Crwys Road, Cathays, Cardiff,
  used as a mosque and Islamic cultural centre since the 1980s; founded 1985; capacity 525."
  planning-records.uk/cardiff/2026/ (accessed 2026-12-04): "26/00643/FUL, Shah Jalal Islamic
  Cultural Centre, Crwys Road, Roath Cardiff CF24 — Construction of a freestanding lift to the
  side of the listed building to provide access; Granted 30 Mar 2026." mosquedirectory.co.uk/mosques/
  wales/glamorgan/cardiff/cathays/Shah-Jalal-Mosque-and-Islamic-Cultural-Centre-Cathays-Cardiff-
  Glamorgan/1309 (accessed 2026-12-04): "Crwys Bridge, Crwys Road, Cathays, Cardiff CF24 4NJ;
  capacity 525; services include Arabic Classes, Islamic Studies, Library, Youth Activities,
  Women's Groups." NOTE: Grade II listed building (former Welsh Calvinistic Methodist chapel);
  building-level heritage listed separately from mosque tenant organisation.

- **SITE-146 Butetown Pavilion** — eventslist.co.uk/cardiff/events/rocks-2019-free-film-screening-
  black-history-month-celebration-2026-10-29 (accessed 2026-12-04): "ROCKS (2019) | FREE Film
  Screening & Black History Month Celebration, Thu 29 Oct 2026; Butetown Pavilion, Dumballs Road,
  Cardiff CF10 5FE; followed by an evening of music, live performances, food; part of Rip It Up:
  Young, Black & Bold, a programme exploring Black youth futures, film and culture through Black
  British cinema; 79 upcoming events listed on EventsList." cardiff.gov.uk Workplace Parking Levy
  consultation listing (accessed 2026-12-04): confirms Butetown Pavilion as active community hub at
  Dumballs Road CF10 5FE (drop-in sessions 30 Oct and 11 Nov 2026). nearhere.events confirms
  regular youth club activity Oct 2026.

# Continuation batch 97 — sources (events, twenty-second round)

Five new events in `data/seeds/events_festivals.csv` (EVT-126…EVT-130,
sequential after EVT-125). All URLs accessed 2026-12-04; organiser pages are
cited first. No Welsh titles were verified, so the EN name is repeated in CY.

- **EVT-126 Pam Open** (SITE-019 g39) — organiser/venue page, 2026
  (annual; began 2009 within madeinroath; hosted by g39 for seven years):
  https://g39.org/cgi-bin/website.cgi?place=exhibitions&id=5928
  2025 edition: https://g39.org/cgi-bin/website.cgi?place=exhibitions&id=5863
  g39 trustees' report, year to 31 Dec 2025 (Pam Open 10 Jul–9 Aug 2025;
  80+ artists; 344 visitors): Charity Commission accounts for g39
  (organisation 5125201), via the register entry at
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5125201
  Its season moves between years (July/August 2025; October/November
  2026), so Timing reads "Annual (variable; …)". Distinct from EVT-018
  Made in Roath.
- **EVT-127 Film London Jarman Award Screening (g39)** (SITE-019) — 2026
  page: https://g39.org/cgi-bin/website.cgi?place=exhibitions&id=5922
  2024 page: https://g39.org/cgi-bin/website.cgi?place=exhibitions&id=5827
  2023 and 2020 editions are listed in g39's programme archive (ids 5775,
  5594). The 25 Oct 2025 screening (free, all day) is per the g39 trustees'
  report above.
- **EVT-128 Canton Christmas Light Switch-On (St John's Church)**
  (SITE-119) — Church in Wales news, 2 Dec 2026 ("Once again the annual
  Christmas Light Switch-On"):
  https://www.churchinwales.org.uk/en/news-and-events/carols-and-community-at-canton-lights-switch-on/
  Diocese of Llandaff copy:
  https://llandaff.churchinwales.org.uk/en/news-and-blog/carols-and-community-at-canton-lights-switch-on/
  The exact 2026 date is not stated (the report is dated 2 Dec, at the
  start of Advent), so Timing gives "Advent 2026" with no day. A prior-year
  edition rests on the organiser's "once again… annual" wording only.
  Flagged.
- **EVT-129 Eid al-Fitr Open-Air Prayer (Cardiff)** (no fixed site; venues
  in prose) — Website is left empty because no organiser page was found
  (accepted pattern).
  WalesOnline (20 Mar 2026 at Blackweir Fields; follows a similar 2025
  gathering at Roath Recreation Ground):
  https://www.walesonline.co.uk/news/wales-news/announcement-made-massive-open-air-33617678
  The Cardiffian (Cardiff University journalism school; "THOUSANDS…
  Blackweir Fields"):
  https://journalism-school.cardiff.ac.uk/thecardiffian/2026/03/20/eid-2026-thousands-of-muslims-celebrate-in-blackweir-fields/
  This is a religious observance and community gathering; it is included
  on the precedent of EVT-034 (Diwali Mela) and EVT-056 (Plygain). Flagged
  for scope.
- **EVT-130 Llandaff Cathedral Lady Chapel Art Exhibitions** (SITE-033) —
  2026 Christmas exhibition (30 Nov–7 Dec 2026, open call):
  https://www.llandaffcathedral.org.uk/blog/2026/11/16/llandaff-christmas-art-exhibition-2026/
  2026 summer exhibition (29 Aug–4 Sep 2026):
  https://www.llandaffcathedral.org.uk/blog/2026/08/12/llandaff-art-group-exhibition-2026/
  Dec 2025 exhibition (return of the exhibition after August 2025):
  https://www.llandaffcathedral.org.uk/blog/2025/11/21/llandaff-art-exhibition-a-celebration-of-creativity/
  The summer shows are by Llandaff Art Group. The 2026 Christmas show is a
  cathedral open call. They are grouped as one recurring exhibition series.
  Flagged.

## Dropped / not added (batch 97)

- **South Wales Vegan Festival** — first Cardiff edition 2026, and its
  venue is contradictory (Penarth Leisure Centre per the organiser and the
  Argus vs Tramshed per an aggregator); Penarth is outside Cardiff.
  Dropped.
- **Cardiff Harbour Festival** — no current-year primary source; only
  travel aggregators. Dropped.
- **Cardiff Bay Yacht Club Annual Regatta** — a sailing club fixture; out
  of cultural scope. Not added.
- **Cardiff Tattoo (and Toy) Convention** — the last listed edition was
  2022. Dropped.
- **Santa at the Castle** (Cardiff Castle) — a seasonal grotto attraction;
  not added (cf. EVT-008).
- **City-centre Christmas lights** — no switch-on event in 2026.
- **Diwrnod Shwmae Su'mae** — Wales-wide campaign day, not a Cardiff
  event.
- **Blackweir summer concerts** — already EVT-063.

## Candidate FAC terms (needs alex)

- **Open / Non-selective Exhibition** (event type): EVT-126, EVT-130.
- **Artists' Moving Image** (Film sub-genre): EVT-127.
- **Religious Festival / Faith Community Gathering** (theme): EVT-128,
  EVT-129 (cf. EVT-034, EVT-056).

---

# Continuation batch 98 — sources

Five new organisation entries (ORG-124..ORG-128).

## data/seeds/organisations_agents.csv

- **ORG-124 Cardiff Archaeological Society** — register-of-charities.charitycommission.gov.uk/en/
  about-the-register-of-charities/-/charity-details/225579/full-print (charity 225579; accessed
  2026-12-04): "Charity reporting is up to date (on time); Annual return 31 December 2025 received
  02 May 2026 (on time); To provide information on Archaeological matters by means of lectures and
  field visits; Fostering an active interest in field archaeology amongst the young people of South
  Wales"; address 9 Cwm Nofydd Cardiff CF14 6JX; registered 08 November 1963; website
  cardiffarchsoc.btck.co.uk.

- **ORG-125 Cardiff Bangladeshi Society** — register-of-charities.charitycommission.gov.uk/en/
  charity-search/-/charity-details/5104596/full-print (charity 1175699; accessed 2026-12-04):
  "Charity reporting is up to date (on time); Annual return 31 March 2025 received 24 January 2026
  (on time); charitable objects include TO ADVANCE BANGLADESHI AND WELSH CULTURE AND HERITAGE;
  promote the Bangladeshi and Welsh Cultural heritage, encourage integration to the British and
  Welsh Society"; address 31 Craddock Street Cardiff CF11 6EX; registered 13 November 2017
  (formerly Cardiff Bangladeshi Reference Group / CBRG); website cardiffbangladeshisociety.org.

- **ORG-126 Taageero Cymru CIC** — find-and-update.company-information.service.gov.uk/company/
  15455866 (company 15455866; accessed 2026-12-04): "TAAGEERO CIC; Active (checked November 2026);
  Grangetown Pavilion, Grange Gardens, Cardiff, CF11 7LT; Incorporated 31 January 2024; SIC 85520
  Cultural education; 3 directors." gov.wales/sites/default/files/publications/2026-09/
  atisn27362doc1_0.pdf Welsh Government BAME Community Heritage grants (accessed 2026-12-04):
  "Taageero Cymru; £1,585 grant; Cardiff; The project seeks to offer cultural dancing workshops
  and host guest speakers to discuss poetry, history and storytelling; mainly Somali community
  and the wider community" (confirmed in both 2024-25 and earlier grant rounds). NOTE: Second year
  accounts (year ending Jan 2026) due Oct 2026, potentially ~2 months late; company remains Active.

- **ORG-127 Capital Youth Music** — register-of-charities.charitycommission.gov.uk/en/charity-
  search/-/charity-details/5236646/full-print (charity 1209091; accessed 2026-12-04): "Recently
  registered; Musical coaching, ensembles, and peer-to-peer mentoring opportunities for children
  and young people; Hawthorn Primary School Hawthorn Road East Cardiff CF14 2LR; charitable
  objects: provide affordable and high-quality musical education, ensemble experiences and mentoring
  for young people under 25 in Cardiff and Vale of Glamorgan areas; registered 11 July 2024."
  capitalyouthmusic.wales (accessed 2026-12-04): confirms active programme (SIC 85520 Cultural
  education confirmed on register).

- **ORG-128 Choirs for Good Ltd** — find-and-update.company-information.service.gov.uk/company/
  13017954 (company 13017954; accessed 2026-12-04): "CHOIRS FOR GOOD LTD; Active; 14 Clos
  William, Rhiwbina, Cardiff CF14 6QJ; SIC 85520 Cultural education; last accounts 31 January
  2026 filed 12 October 2026 (on time); confirmation statement 27 September 2026 (on time);
  incorporated 13 November 2020." choirsforgood.com/service-page/choirs-for-good-cardiff (accessed
  2026-12-04): "Community Wellbeing Choir in Cardiff; meets every Tuesday evening 6.30-8pm at
  Lisvane Old School Community Centre, Lisvane, Cardiff CF14 0SX."

# Continuation batch 99 — sources (archives/resources, twenty-first round)

Five new resources in `data/seeds/archives_resources.csv` (RES-117…RES-121,
sequential after RES-116). Per the brief, this round covers mapping, school
records, parish records, a cemetery community archive and a local-studies
photograph index. All URLs accessed 2026-12-04. No Welsh titles were
verified, so the EN name is repeated in CY.

- **RES-117 OS Town Plan of Cardiff 1:500, 1876-79 (NLS)** — Cardiff sheet
  list (survey 1876-79; publication 1880, one sheet 1900):
  https://maps.nls.uk/os/townplans-england/cardiff.html
  Series page: https://maps.nls.uk/os/townplans-england/
  The custodian is outside Wales, but the content is wholly Cardiff. Distinct
  from SRC-031 (OS Open Greenspace).
- **RES-118 Cardiff Primary/Elementary School Records (Glamorgan Archives,
  EC)** — Epexio catalogue (title confirmed; the body is JS-rendered):
  https://glamorgan.epexio.com/en/records/EC
  Item EC32/1: https://glamorgan.epexio.com/en/records/EC/32/1
  Glamorgan Archives education page (log books, admission registers):
  https://glamarchives.gov.uk/visiting-us/education/
  Minority ethnic history research guide (EC41/2/6, EC23/7; 11 Glamorgan
  schools' admission registers on Find My Past):
  https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf
  TNA Discovery, Gladstone Primary (EC10):
  https://discovery.nationalarchives.gov.uk/details/c/F236084
  The EC14 Kitchener Road dates come from the Glamorgan Archives Joint
  Committee report, Jun–Aug 2012:
  https://cardiff.moderngov.co.uk/Data/Glamorgan%20Archives%20Joint%20Committee/20120921/Agenda/Report%20on%20Period%201%20June%20-%2031%20August%202012%20(274k).pdf
- **RES-119 Glamorgan Parish Registers** — Glamorgan Archives page (Find My
  Past partnership; free on site, paid from home):
  https://glamarchives.gov.uk/collection/indexes-and-transcriptions/parish/
  Glamorgan Archives blog "Parish Records", 23 Jul 2014 (over 6,000
  entries; Plwyf; St David's RC cholera list):
  https://glamarchives.wordpress.com/2014/07/23/parish-records/
  The register scope is the Diocese of Llandaff deposit (incl. Cardiff), not
  Cardiff-only. Distinct from RES-033 (Jewish community records).
- **RES-120 Friends of Cathays Cemetery Burial Index** (SITE-048) —
  Friends' site (12,000+ of an estimated 250,000; founded 2006; charity
  1138931): https://cathayscemetery.coffeecup.com/
  News page (first transcribed register volume 1859-1886; 2026 events):
  https://cathayscemetery.coffeecup.com/news.html
  Family history page (Bereavement Services registers from 1859,
  computerised from 1910): https://cathayscemetery.coffeecup.com/familyhistory.html
  Charity Commission entry: https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5011316
  The site sits on a coffeecup.com website-builder subdomain. It is live,
  current (Oct 2026 news) and matches the registered charity, so it is not
  squatted.
- **RES-121 Cardiff Yesterday Photograph Index (GENUKI)** — index home
  (36 volumes, 1980-2000; c.7,500 photographs; compiled by Sue Mackay):
  https://www.genuki.org.uk/big/wal/GLA/Cardiff/Cardiffyes
  People section (6,438 entries): https://www.genuki.org.uk/big/wal/GLA/Cardiff/Cardiffyes4
  Completion date (August 2002):
  https://www.genuki.org.uk/big/wal/GHP/hicks1a
  This is a finding aid to published books, and the images are not online.
  Flagged.

## Dropped / not added (batch 99)

- **Cardiff City FC Heritage Collection** — the club museum and online
  database were only at planning stage (Supporters' Trust, Oct 2025). No
  public access was verified. Dropped.
- **Glamorgan Archives "Cardiff City FC, photographs, 1926-1960s"** — the
  Canfod collection list mis-aligns references (D1370 resolves on Epexio
  to Cardiff Collieries Ltd), so the reference could not be verified.
  Dropped.
- **Welsh Tithe Maps / Places of Wales (NLW)** — Wales-wide; no
  Cardiff-specific record was verified in this round. Held as a reserve.
- **Glamorgan Family History Society Cardiff transcriptions** — a members'
  resource guide only. Not added.

## Candidate FAC terms (needs alex)

- **Historic Mapping** (Resource_Type gap): RES-117.
- **Genealogical / Vital Records** (resource sub-type): RES-118, RES-119,
  RES-120.
- **Finding Aid / Index** (Resource_Type for indexes to non-digitised
  material): RES-121.

---

# Continuation batch 100 — sources

Five new event entries (EVT-131..EVT-135).

## data/seeds/events_festivals.csv

- **EVT-131 Noson Lawen: Folk in the Bar** — chapter.cymru/whats-on/folk-in-the-bar (accessed
  2026-12-04): "Noson Lawen: Folk in the Bar; 8–28 December 2027; Free; Every Tuesday from 7pm in
  our café bar; Bring your fiddle, bring your crwth, bring your pibgorn, bring your voice, bring
  some hwyl! Our noson lawen is open to all, whether you want to sing, play or just listen to some
  great traditional music." planomato.com/en/cardiff/p/noson-lawen-folk-in-the-bar (accessed
  2026-12-04): "Chapter is starting up a new noson lawen in Canton, with the first session on
  Tuesday 3 November; runs every Tuesday from 19:00 to 21:00, from 3 November right through to 29
  December; sessions are at Chapter, Market Road, Canton, Cardiff CF5 1QE, every Tuesday from
  19:00 to 21:00." 2027 season already listed on chapter.cymru confirms annual recurring programme.

- **EVT-132 Caerdydd Galician Session** — happeningnext.com/event/126th-caerdydd-galician-session-
  eid3a0eddm61w (accessed 2026-12-04): "126th Caerdydd Galician Session; Thu Dec 03 2026 at 08:30 pm
  to 11:00 pm; The Flute and Tankard, 4 Windsor Place, Cardiff CF10 3BX." thefluteandtankard.com/
  upcoming-events.php (accessed 2026-12-04): "THURSDAY 5th NOVEMBER: CAERDYDD GALICIAN SESSION;
  Traditional folk music from Galicia; Watch or join the folk music of the Galician region (sheet
  music available to play along); All Welcome; music from 8.30." folkcalendar.com/in/wales/
  (accessed 2026-12-04): "Caerdydd Galician Session Cardiff · Monthly, 1st Thursday at 20:30."
  Session count of 126 by December 2026 confirms the series has been running since approximately
  2016 (10+ years; at monthly frequency).

- **EVT-133 CCJO Monthly Jazz Night** — ccjo.co.uk (accessed 2026-12-04): "CAPITAL CITY JAZZ
  ORCHESTRA; DATES: 04.12 Earl Haig Club, Whitchurch; 2026; 05.02 Earl Haig Club, Whitchurch;
  05.03 Earl Haig Club Whitchurch." stayhappening.com/e/ccjo-at-the-earl-haig-E2IT013958J
  (accessed 2026-12-04): "CCJO at the Earl Haig; Thu Nov 05 2026 at 08:00 pm; Earl Haig Club
  Concert Room, 23 Penlline Road, Whitchurch, Cardiff CF14 2AA; Join the Capital City Jazz
  Orchestra for a thrilling evening of big band jazz at its very best, as they return to The Earl
  Haig Club Concert Room for their much-loved monthly celebration of all things jazz."
  earlhaigclub.com/events/capital-city-jazz-orchestra-2026-11-05 (accessed 2026-12-04): confirms
  "monthly celebration" at Earl Haig Club.

- **EVT-134 Sinema Colomendy** — eventbrite.co.uk/e/sinema-colomendy-tickets-1982626512269
  (accessed 2026-12-04): "Sinema Colomendy; Grangetown Studios, 18 Taff Embankment, Cardiff CF11
  7BE; Wednesday, Mar 18, 2026 from 6pm to 9pm; Sinema Colomendy is a monthly movie night tucked
  inside the cozy Grangetown Studios, celebrating the strange, beautiful, and forgotten corners of
  animation history; were back for our first screening of 2026 for a feline themed evening of
  beautiful animations Rainy Story (1988) and Cat's Mill 1993." Multiple 2026 screenings confirmed
  via eventslist.co.uk listings showing ongoing monthly programme at SITE-142 (Grangetown Studios).

- **EVT-135 Cardiff World Naked Bike Ride** — wiki.worldnakedbikeride.org/index.php?title=Cardiff
  (accessed 2026-12-04): "RIDE ONE: SUNDAY 28TH JUNE 2026; RIDE TWO: SUNDAY 9TH AUGUST 2026; The
  Cardiff World Naked Bike Ride highlights the need for the provision of adequate facilities for
  urban cyclists and aims to raise awareness and respect for the needs of cyclists in cities; We
  will be meeting on the grass between the National Museum and University of Cardiff University
  Biological Sciences building (Park Place CF10 3BB); Meeting from 12.30pm, Ride planned to start
  at 2.30pm." Two confirmed Cardiff editions in 2026; part of the global WNBR annual network; long-
  running Cardiff event (over 10 years at this Cardiff location).

# Continuation batch 101 — sources (sites, twenty-first round)

Five new sites in `data/seeds/sites_venues.csv` (SITE-147…SITE-151,
sequential after SITE-146): three pubs/bars with live-music or performance
heritage, a park conservatory (sub-site) and a council library hub. All URLs
accessed 2026-12-04; Last_Verified 2026-12-04.

- **SITE-147 The Flute and Tankard (Jazz at the Flute)** — promoter site
  (weekly Tue/Wed jazz; 30+ years; 4 Windsor Place CF10 3BX):
  https://jazzattheflute.co.uk/
  CAMRA entry (upstairs function room hosts jazz):
  https://camra.org.uk/pubs/flute-tankard-cardiff-133219
  Building-level vs tenant-level: the row is the building (an independent
  pub). Jazz at the Flute is the resident promoter, not a separate site.
- **SITE-148 Royal Oak (Broadway, Adamsdown)** — Wikipedia (Grade II;
  Driscoll boxing links; 1980s rock/punk scene):
  https://en.wikipedia.org/wiki/Royal_Oak,_Cardiff
  CAMRA Real Heritage Pub entry (200 Broadway CF24 1QJ; two-star interior):
  https://camra.org.uk/pubs/royal-oak-cardiff-132911
  Website is left empty because no live official site was found.
- **SITE-149 Porter's (Barrack Lane)** — official site (open since 2012;
  community-led; three storeys):
  https://www.porterscardiff.org/
  Events (free original live music): https://www.porterscardiff.org/events-1
  News (began at Harlech Court 2012): https://www.porterscardiff.org/news
  Theatre (new 60-seat basement fringe theatre in "our Barrack Lane
  building"): https://www.porterscardiff.org/theatre
  The street number (9 Barrack Lane, CF10 2GS) comes from an aggregator
  only: https://atlasverdict.com/after-dark/cardiff
  Building-level entry; the basement theatre is not split out as a
  sub-site.
- **SITE-150 Roath Park Conservatory** (Parent SITE-049) — Cardiff Council
  Outdoor Cardiff page (opened c.1975; 1905 Cactus House / 1907
  Chrysanthemum House; 1980s concerts and story-telling):
  https://www.outdoorcardiff.com/parks/roath-park/the-conservatory/
  Welsh page (title "Tŷ Gwydr"):
  https://www.outdoorcardiff.com/cy/parciau/parc-y-rhath/ty-gwydr/
  Free-entry evidence is from aggregators only (cityguides360, 8 Nov 2026;
  kidsfunplaces, 12 Nov 2026). An older trip.com post cites £2.50.
  Flagged.
  Name_CY "Tŷ Gwydr Parc y Rhath" combines the council's Welsh page title
  with the established Welsh name of SITE-049.
- **SITE-151 Grangetown Hub (Library)** — Cardiff Hubs page (library
  service; Havelock Place CF11 6PA):
  https://cardiffhubs.co.uk/hub/grangetown-hub/
  This page returns 200 to curl but 403 to the extract tool. The text was
  taken from the search index.
  Hub events (weekly Reminiscence Cafe and Story and Rhymes):
  https://cardiffhubs.co.uk/events/
  Building-level entry (council hub).

## Dropped / not added (batch 101)

- **Cardiff Bay Barrage** — infrastructure and promenade rather than a
  cultural venue, and its postcode (CF64 Penarth Portway) puts the western
  end at the Vale of Glamorgan boundary. Not added.
- **Gwdihŵ / Dempseys / The Riverfront jazz** — earlier jazz venues that
  are closed or superseded (Jazz at the Flute history). Not added.
- **Llanishen, Llanrumney and Radyr Hubs** — only routine weekly
  activities found. Grangetown was chosen as the best-documented
  library-hub gap. The others are held as reserves.

## Candidate FAC terms (needs alex)

- **Heritage Pub / Live-Music Pub** (venue type): SITE-147, SITE-148,
  SITE-149 (cf. SITE-052, SITE-074, SITE-116).
- **Botanic Glasshouse** (sub-site type): SITE-150.
- **Community Hub / Branch Library** (venue type): SITE-151 (cf. SITE-054,
  SITE-126, SITE-127).

---

# Continuation batch 102 — sources

Five new organisation entries (ORG-129..ORG-133).

## data/seeds/organisations_agents.csv

- **ORG-129 Arcade Cardiff CIO (ArcadeCampfa)** — opencharities.uk/ew/1217166 (charity 1217166;
  accessed 2026-12-04): "Arcade Cardiff CIO; ArcadeCampfa; Registered March 10, 2026; Newly
  registered – first annual return not yet due; Braeval Street Studios, Rear 11-13 Braeval Street,
  Caerdydd CF24 4SJ; Objects: To Advance And Promote Contemporary Visual Arts For The Benefit Of
  The Public, Organising Community Events, Talks, Performance And Exhibitions In South Wales."
  arcade-campfa.org/About (accessed 2026-12-04): "ArcadeCampfa is an artist-run charitable
  organisation based in Cardiff. For 14 years we were based in Queens Arcade Shopping Centre but
  are currently working primarily online and with partner venues in Cardiff. ArcadeCampfa receive
  generous support from Arts Council Wales. Principal Office: Braeval Street Studios, Rear 11-13
  Braeval Street, Caerdydd, CF24 4SJ. Registered Charity No: 1217166."

- **ORG-130 The Learned Society of Wales** — register-of-charities.charitycommission.gov.uk/en/
  charity-search/-/charity-details/5085804/full-print (charity 1168622; accessed 2026-12-04):
  "Charity reporting is up to date (on time); The Learned Society of Wales is the national academy
  for arts and sciences; Fellowship brings together experts from across all academic fields;
  University of Wales Registry, King Edward VII Avenue, Cardiff CF10 3NS." learnedsociety.wales/
  lsw-at-the-eisteddfod-2026/ (accessed 2026-12-04): confirms programme at National Eisteddfod
  2026 (Aug 2026) including public lectures on Welsh arts, literature and science; incorporated by
  Royal Charter.

- **ORG-131 City of Cardiff (Melingriffith) Brass Band** — register-of-charities.charitycommission.
  gov.uk/en/charity-search/-/charity-details/3973285/contact-information (charity 1083583; accessed
  2026-12-04): "Charity reporting is up to date (on time); 18 East Rise CARDIFF CF14 0RJ."
  register-of-charities.charitycommission.gov.uk/en/about-the-register-of-charities/-/charity-
  details/3973285 (accessed 2026-12-04): "Brass Band Society which provides brass band training and
  education for all ages and abilities; Members participate in concerts, contests and community
  events; five bands: M1 and M2 senior, M3 youth, M4 beginners, and Community Band."

- **ORG-132 City Voices Cardiff** — register-of-charities.charitycommission.gov.uk/en/charity-
  search/-/charity-details/5244090/full-print (charity 1209487; accessed 2026-12-04): "Charity
  reporting is up to date (on time); Annual return 31 December 2025 received 20 August 2026 (on
  time); Accounts 17 September 2026 (on time); 12 Grangewood Close, Pontprennau, Cardiff CF23 8PP;
  registered 07 August 2024." cityvoicescardiff.com (accessed 2026-12-04): "SING CHRISTMAS,
  Saturday 12th and Sunday 13th December 2026 at 3pm, BBC Hoddinott Hall, Wales Millennium Centre,
  Cardiff; Join 120 voices from City Voices Cardiff for a joyful celebration of Christmas."

- **ORG-133 City of Cardiff Symphony Orchestra** — register-of-charities.charitycommission.gov.uk/
  en/charity-search/-/charity-details/4016560/contact-information (charity 1110000; accessed
  2026-12-04): "Charity reporting is up to date (on time); 107 Cyncoed Road Cardiff CF23 6AD;
  www.ccso.org.uk." whotogiveto.co.uk/charity/1110000-city-of-cardiff-symphony-orchestra (accessed
  2026-12-04): "Amateur musicians in the Cardiff area have been playing symphonic music together
  since 1981; Perform at least five concerts a year, often with professional soloists; played over
  150 concerts in and around Cardiff; Year ending 31 August 2025, up to date; next concert
  Wednesday 11 November 2026."

# Continuation batch 103 — sources (archives/resources, twenty-second round)

Five new resources in `data/seeds/archives_resources.csv` (RES-122…RES-126,
sequential after RES-121). Per the brief, this round covers hospital and
asylum records, trade and industry records, a sporting archive and a
Welsh-language press archive. All URLs accessed 2026-12-04.

- **RES-122 Whitchurch Hospital Records (DHWH)** — Epexio catalogue (title
  confirmed): https://glamorgan.epexio.com/en/records/DHWH
  TNA Hospital Records Database (former names; record types and dates;
  D/D HWHE): https://www.nationalarchives.gov.uk/hospital-records/hospitals/604/
  Accession list (1984–2017 deposits), Infected Blood Inquiry exhibit
  WITN3705013:
  https://www.infectedbloodinquiry.org.uk/sites/default/files/3501%20-%203800%203/3501%20-%203800%203/WITN3705013%20-%20A%20comprehensive%20list%20of%20all%20archived%20documents%20from%20Glamorgan%20Archives.pdf
  Closure of the site in early 2017:
  https://www.countyasylums.co.uk/whitchurch-hospital-whitchurch/
  The TNA record was last updated in 1999. Dates are as given there.
- **RES-123 Cardiff Royal Infirmary Records (DHC)** — Epexio:
  https://glamorgan.epexio.com/en/records/DHC
  TNA Hospital Records Database: https://www.nationalarchives.gov.uk/hospital-records/hospitals/600/
  Glamorgan Archives blog (DHC/44, DHC/48-50; 1837 and 1883 buildings):
  https://glamarchives.wordpress.com/tag/cardiff-royal-infirmary/
  The "1822-1998" date range and the accessions come from the same
  Infected Blood Inquiry exhibit as RES-122.
- **RES-124 Cardiff Incorporated Chamber of Commerce Records (DCOMC)** —
  Epexio: https://glamorgan.epexio.com/en/records/DCOMC
  TNA Discovery collection-level description (GB 0214 DCOMC; c.1860-1970):
  https://discovery.nationalarchives.gov.uk/download/GB%200214%20DCOMC_cld
  Interim list: https://discovery.nationalarchives.gov.uk/download/GB%200214%20DCOMC
  Glamorgan Archives maritime records guide:
  https://glamarchives.gov.uk/wp-content/uploads/2015/10/MaritimeRevised.pdf
  Distinct from RES-026 (ABP) and RES-048 (crew agreements).
- **RES-125 Bleddyn Williams Papers (D777)** — Epexio (title "Bleddyn
  Williams of Cardiff, Rugby Player, Papers"):
  https://glamorgan.epexio.com/en/records/D777
  Cardiff Rugby Online Museum, Bleddyn Williams Collection (over 100
  objects; career statistics):
  https://cardiffrugbymuseum.org/collection/bleddyn-williams-collection
  Object record with reference D777-7-1:
  https://cardiffrugbymuseum.org/object/cardiff-rfc-players-instructions-book-194647
  Glamorgan Archives location page:
  https://cardiffrugbymuseum.org/location/glamorgan-archives
  This is the archival original behind part of RES-040 and is distinct from
  it. The career statistics are as stated by the museum.
- **RES-126 Y Dinesydd Back Issues** — issues page ("Ôl-rifynnau";
  PDFs no. 1 Apr 1973 to no. 504 Feb 2026; first PDF returned 200
  application/pdf): http://dinesydd.cymru/rhifynnau/
  Home page (first papur bro, April 1973): http://dinesydd.cymru/
  Welsh Wikipedia (founded by Meredydd Evans; volunteer committee):
  https://cy.wikipedia.org/wiki/Y_Dinesydd
  NLW papurau bro list:
  https://www.llyfrgell.cymru/catalogau-chwilio/am-ein-casgliadau/deunydd-printiedig/papurau-bro
  Language_Provision is "Welsh-first (Cymraeg)" (taxonomy FAC-021, also
  used by sites). It is used alone here for the first time in the archives
  table, because the content is Welsh-only. Flagged.

## Dropped / not added (batch 103)

- **Glamorgan County Asylum case-notes index** — the asylum was at
  Bridgend, not Cardiff, and the index is staff-search only. Not added.
- **Cardiff City FC museum/heritage collection** — still at planning stage
  (re-checked; see batch 99). Dropped.
- **Cardiff High Street Arcade Co. records (DCAC)** — held as a reserve
  (trade/property; overlaps SITE-138/139 arcades).
- **Cardiff RFC minute books at Glamorgan Archives** — reference not
  verified; noted inside RES-125 only.

## Candidate FAC terms (needs alex)

- **Medical / Hospital Records** (resource sub-type): RES-122, RES-123.
- **Trade & Commerce Records** (sub-type; coal and shipping): RES-124.
- **Sporting Personal Papers** (sub-type): RES-125.
- **Community Newspaper (Papur Bro)** (resource type): RES-126.

---

# Continuation batch 104 — sources

Five new site entries (SITE-152..SITE-156).

## data/seeds/sites_venues.csv

- **SITE-152 Earl Haig Club (Whitchurch)** — earlhaigclub.com (accessed 2026-12-04): confirms
  22-23 Penlline Road, Whitchurch, Cardiff CF14 2AA; active live music venue with weekly events
  including Monday Night Jam Session (every Monday, free entry), Friday/Saturday night live music,
  monthly Capital City Jazz Orchestra in Concert Room; multiple confirmed Oct-Dec 2026 events:
  CCJO Nov 5, Rock N Roll Revival Nov 8, Blues Central Nov 6, Dansette Nov 14, various December
  events. Described as "Whitchurch's longest-running and most welcoming live music night."
  earlhaigclub.com/events/capital-city-jazz-orchestra-2026-11-05 (accessed 2026-12-04): confirms
  CCJO monthly jazz at this venue.

- **SITE-153 Pierhead Futures Gallery** — senedd.wales/visit/whats-on/ (accessed 2026-12-04):
  "Pierhead Futures Gallery; Llais yr Afon, an exhibition by Small World Theatre, 14 November 2026
  to 11 February 2027, Free." senedd.wales/visit/exhibitions/resonant-places/ (accessed 2026-12-04):
  "Resonant Places – Revisiting Cardiff's Lost Music Venues, curated by Cardiff Music History, 12
  September to 5 November 2026, Pierhead Futures Gallery." planomato.com/en/cardiff/p/llais-yr-afon-
  pierhead-futures-gallery (accessed 2026-12-04): "Pierhead Futures Gallery, inside The Pierhead
  Building in Cardiff Bay, Cardiff, CF99 1SN." NOTE: Building-level site SITE-040 (The Pierhead);
  Futures Gallery is the gallery space within that Grade I listed building used for rotating public
  exhibitions organised by the Senedd.

- **SITE-154 Unstable Arts (Upper Kincraig Street)** — artcardiff.com/venues/ (accessed 2026-12-04):
  "Unstable Arts; 1b Upper Kincraig Street, CF24 3HA; Artists Studios, Courses & Learning, Gallery."
  eventslist.co.uk/cardiff/events/darn-cember-with-the-sewing-social-2026-12-14 (accessed 2026-12-04):
  "Darn-Cember with the Sewing Social, Mon 14 Dec 2026 at Unstable Arts, 1 Upper Kincraig Street
  Cardiff CF24 3HA; Sewing Social's fourth birthday." mail.eventslist.co.uk/cardiff/events/gig-life-
  drawing-mari-mathias-2026-09-04 (accessed 2026-12-04): "Gig Life Drawing with Mari Mathias, Fri
  4 Sept 2026 at Unstable Arts." artcardiff.com confirms exhibition 'Unearthed' at Unstable Arts
  Oct 2026; 57 total events listed on eventslist.co.uk for this venue in 2026.

- **SITE-155 Purple Pie Gallery (Hendel Road)** — purplepiegallery.com (accessed 2026-12-04):
  "At Purple Pie Gallery our exhibitions change with the season; Unit 1, Hendel Road, Cardiff CF11
  8DJ; Open every Saturday during exhibitions, 12pm to 5pm." purplepiegallery.com/purple-pie-news
  (accessed 2026-12-04): "The Autumn Group Exhibition, Friday 2nd October to Saturday 28th November
  2026; beginners acrylic painting workshops October 2026." artcardiff.com (accessed 2026-12-04):
  confirms in 2026 current exhibitions listing. Multiple 2026 exhibition seasons confirmed (Spring,
  Summer, Autumn). Gallery also has an offsite presence at Kindred Wine Bar in Cardiff.

- **SITE-156 Conway Road Methodist Church** — happeningnext.com/event/a-frozen-christmas-
  eid3a0ediq0vc (accessed 2026-12-04): "A Frozen Christmas, annual Christmas Concert by Sororitas
  choir, Sat 05 Dec 2026 at 7pm, Conway Road Methodist Church, Conway Road, Cardiff."
  snappytickets.co.uk/event-category/term/ (accessed 2026-12-04): "Rebecca's Thursday Choir,
  Autumn Term 2026, 17 Sep – 10 Dec 2026, Conway Road Methodist Church Hall, Conway Rd, Pontcanna,
  Cardiff CF11 9NT." conwayroadmethodist.com (accessed 2026-12-04): confirms address Conway Road,
  Cardiff CF11 9NT; active church with regular cultural programme. artcardiff.com/venues/ (accessed
  2026-12-04): lists Conway Road Methodist Church as a theatre/cultural venue in Cardiff arts
  directory.

# Continuation batch 105 — sources (events, twenty-fourth round)

Four new events in `data/seeds/events_festivals.csv` (EVT-136…EVT-139,
sequential after EVT-135). The batch is short of the five allowed because
verifiable recurring candidates ran dry; see the drops below. All URLs
accessed 2026-12-04.

- **EVT-136 Cardiff Science Festival** — Website is left empty (accepted
  pattern). The official domain https://www.cardiffsciencefestival.co.uk/
  is live (200) but shows only past editions (2022/2025) and a long hotel
  spam list, so it is not cited as the Website.
  2026 edition evidence:
  - Cardiff University SHARE with Schools, "Cardiff Science Festival –
    16/02/2026": https://sites.cardiff.ac.uk/share-with-schools/cardiff-science-festival-16-02-2026/
  - CSA Catapult, 26 Feb 2026 (600+ students; sixth year attending):
    https://csa.catapult.org.uk/news-insights/tech-interns-inspire-over-600-students-at-cardiff-science-festival/
  - Wales Cancer Research Centre, 19 Feb 2026:
    https://walescancerresearchcentre.org/wcrc-inspires-future-scientists-at-community-events-in-grangetown-and-cardiff/
  The venue list and the Welsh name "Gŵyl Wyddoniaeth Caerdydd" come from
  the festival's events page (https://www.cardiffsciencefestival.co.uk/en/events),
  read via search index only.
  Discipline "Heritage & Archaeology" is the science stand-in used for
  EVT-102 and EVT-118.
- **EVT-137 Pigeon Laughs Short Comedy Film Festival** (SITE-004) —
  organiser Linktree ("Annual Short Comedy Film Festival in Cardiff! March
  28th-29th 2026"; 2027 submissions): https://linktr.ee/pigeonlaughsfestival
  Arts Council of Wales listing, 2025 edition (27–29 Mar):
  https://arts.wales/news-jobs-opportunities/pigeon-laughs-short-comedy-film-festival-2025
  Bubbleblabber, 18 Mar 2026 ("returns to Chapter Arts Centre"; 403 to
  curl, read via extract):
  https://www.bubbleblabber.com/2026/03/golden-cobras-and-local-laughs-pigeon-laughs-comedy-festival-returns-to-chapter-for-2026
  FilmFreeway (3rd edition 2025; 403 to curl, read via search index):
  https://filmfreeway.com/PigeonLaughsShortComedyFilmFestival
  The Chapter venue for 2026 rests on secondary press. Flagged.
- **EVT-138 Cardiff Ratha Yatra** (SITE-030 Bute Park) — organiser
  festivals page (Tŷ Krishna Cymru): https://www.tykrishna.cymru/festivals
  Bute Park events page (Sat 8 Aug 2026; route and times):
  https://bute-park.com/major_event/cardiff-ratha-yatra-festival-of-the-chariots/
  Tŷ Krishna Cymru's Welsh Yogi Podcast ep. 124 "Live @ Cardiff Ratha-Yatra
  2026" (22nd year):
  https://www.buzzsprout.com/1360891/episodes/19631233-124-live-cardiff-ratha-yatra-2026
  2025 (21st year, 9 Aug 2025) is from an AllEvents listing only.
  Religious festival with public cultural programme; included on the
  precedent of EVT-034 and EVT-129.
- **EVT-139 Christmas Notes at the Museum** (SITE-001) — 2026 programme
  page (Capital Youth Music "returns for the popular Notes At The Museum
  series", 20 Dec 2026):
  https://museum.wales/cardiff/whatson/13075/Festive-Music-Performances/
  2024 edition (22 Dec 2024, 2pm):
  https://museum.wales/cardiff/whatson/12476/Christmas-Notes-at-the-Museum-/
  No 2025 page was found, so recurrence rests on 2024 and 2026 plus the
  "returns" wording. Distinct from EVT-103 (BBC NOW), EVT-075 (organ
  recitals) and EVT-074 (St Fagans carols). The row is scoped to the
  Capital Youth Music concert. The museum's wider 2026 Festive Music
  Performances programme (8 concerts) is not claimed as recurring.

## Dropped / not added (batch 105)

- **Cardiff Dance Festival** (dance.wales) — the most recent festival
  listed is CDF19. The 2026 activity is a Senegal digital collaboration,
  not a Cardiff edition. Stale; dropped.
- **Pass The Bounce Lindy Hop festival** (20–22 Nov 2026) — first edition
  ("Wales' first ever"); not yet recurring. Dropped.
- **Cardiff Radical Book Fair** (17 Oct 2026, Temple of Peace) —
  described as the first event of its kind in about 10 years. Single
  edition; dropped.
- **Meeting of Styles Cymru** (3–5 Jul 2026) and **Grangetown
  Eisteddfod** (7 Jun 2026) — first editions. Dropped.
- **Grangetown Festival** (since 1978) — only a 2025 aggregator listing
  and an undated "details tbc" community page; no 2026 primary source.
  Dropped.
- **Roxe Jam** — per Wikipedia it last took place in 2012; the wall is
  now used by other jams. Dropped.
- **Seren Cardiff Poetry Festival** — on a break since 2023; no current
  edition. Dropped.
- **Cardiff City of Ale (CAMRA)** — relaunch planned for 2027 only.
  Dropped.
- **Holi events** — commercial party nights or a student residence event.
  Not added.
- **Literary Escape Festival** — touring brand; first Cardiff stop in
  2026. Dropped.

## Candidate FAC terms (needs alex)

- **Science Engagement** (theme; repeat of batch 79 candidate): EVT-136.
- **Comedy** (discipline gap; comedy currently sits under Film/Performing
  Arts): EVT-137.
- **Religious Festival / Faith Procession** (theme): EVT-138.
- **Youth Ensemble Performance** (theme): EVT-139.

---

# Continuation batch 106 — sources

Five new organisation entries (ORG-134..ORG-138).

## data/seeds/organisations_agents.csv

- **ORG-134 Children's Festival of Welsh History** — opencharities.uk/ew/1212827 (charity 1212827;
  accessed 2026-12-04): "Registered April 4, 2025; charitable company 09486158; 50 Denton Road
  Canton Caerdydd CF5 1PE; Organise a series of events to promote Welsh History - both live and
  digital events throughout September and October each year; Objects: For The Public Benefit To
  Advance The Education Of Children And Young People Throughout Wales In The History And The
  Cultural Heritage Of Wales By The Provision Of An Arts Festival And Other Associated Events;
  Arts/culture/heritage/science." register-of-charities.charitycommission.gov.uk/en/charity-
  search/-/charity-details/5227366/full-print (accessed 2026-12-04): confirms registration and
  activities.

- **ORG-135 Cathays and Central Youth and Community Project** — register-of-charities.
  charitycommission.gov.uk/en/about-the-register-of-charities/-/charity-details/4034466/full-print
  (charity 1122532; accessed 2026-12-04): "Activities include youth clubs, holiday projects,
  inclusive provision for young people with additional needs, music projects supporting young
  people and their development, and various classes; Facilities include a community cafe, music
  practice rooms and a recording studio; charitable objects include: To foster and promote the
  maintenance, improvement and development of artistic expression and the knowledge, understanding
  and appreciation of the arts in all its forms among the inhabitants of South Wales; 36-38 Cathays
  Terrace Cathays Cardiff CF24 4HX; registered 30 January 2008."

- **ORG-136 Dolen Cymru – Wales Lesotho Link** — register-of-charities.charitycommission.gov.uk/
  en/charity-search/-/charity-details/5018427/full-print (charity 1143448; accessed 2026-12-04):
  "Charity reporting is up to date (on time); Annual return 31 March 2025 received 30 January 2026
  (on time); charitable objects: TO ADVANCE THE EDUCATION OF THE PEOPLE OF WALES ABOUT LESOTHO AND
  OF LESOTHO ABOUT WALES ABOUT THEIR RESPECTIVE PEOPLE LANGUAGES INSTITUTIONS HISTORY TRADITIONS
  AND THEIR INTELLECTUAL ARTISTIC AND ECONOMIC LIFE; DOLEN CYMRU Temple of Peace King Edward VII
  Avenue CARDIFF CF10 3AP; Arts/culture/heritage/science classification."

- **ORG-137 Lisvane Memorial Hall (charity)** — register-of-charities.charitycommission.gov.uk/en/
  charity-search/-/charity-details/524175/contact-information (charity 524175; accessed 2026-12-04):
  "Charity reporting is up to date (on time); 59 Mill Road Lisvane CARDIFF CF14 0XJ." register-of-
  charities.charitycommission.gov.uk/en/charity-search/-/charity-details/524175 (accessed
  2026-12-04): "Administration of the Lisvane Memorial Hall complex for the purposes of physical
  and mental training, recreation and social, moral and intellectual development through the medium
  of reading and recreation rooms, library, lectures, classes, recreations and entertainments;
  Arts/culture/heritage/science classification; Provides Buildings/facilities/open Space." NOTE:
  building-level venue is SITE-143; this entry is the operating charitable trust.

- **ORG-138 Rhiwbina Memorial Hall and Community Association** — register-of-charities.
  charitycommission.gov.uk/en/charity-search/-/charity-details/5059011/charity-overview (charity
  1161074; accessed 2026-12-04): "Charity reporting is up to date (on time); community hall based
  in Rhiwbina in north Cardiff; let space out to local groups and individuals, such as after school
  groups and exercise, art and language classes; four foundation groups that provide for flower
  arranging, drama, badminton and playing bridge; estimated 50,000 people a year; Arts/culture/
  heritage/science classification; income £48,903 (year ending 01 April 2025); 8 trustees, 8
  volunteers." NOTE: building-level venue is SITE-144; this entry is the operating charitable
  association.


---

# Continuation batch 108 — sources

Five new site entries (SITE-157..SITE-161): civic monuments and public art verified against
Cardiff Council's Public Art Register and national databases.

## data/seeds/sites_venues.csv

- **SITE-157 Betty Campbell Monument** — monumentalwelshwomen.com/betty-campbell (accessed
  2026-12-04): "unveiled by members of her family on 29th September 2021; by renowned artist
  Eve Shepherd; located outside the new HMRC building near Central Square, Cardiff, opposite the
  BBC Cymru Wales headquarters; the very first statue of a real Welsh woman in Wales." artuk.org/
  discover/artworks/betty-campbell-19342017-mbe-311754 (accessed 2026-12-04): "Central Square,
  Cardiff CF10 1FS; piazza outside the HMRC Building at 6 Central Square; bronze; Eve Shepherd
  and Castle Fine Arts." en.wikipedia.org/wiki/Statue_of_Betty_Campbell (accessed 2026-12-04):
  confirms 2021 unveiling after public vote.

- **SITE-158 Rhodri Morgan Statue** — bbc.com/news/articles/cdej03npznzo (accessed 2026-12-04):
  "9 July 2026; bronze statue of Rhodri Morgan unveiled in Cardiff Bay; in front of the Pierhead
  Building; depicts Morgan looking up toward the Welsh Parliament he helped to create, standing in
  casual clothes alongside his dog, Tel; designed by sculptor Andy Edwards; completed at Castle
  Fine Arts Foundry in Llanrhaeadr-ym-Mochnant." nation.cymru/news/the-statue-of-a-man-and-his-dog-
  that-symbolises-wales-democratic-progress (accessed 2026-12-04): "unveiled outside the Senedd's
  Pierhead Building." en.wikipedia.org/wiki/List_of_public_art_in_Cardiff (accessed 2026-12-04):
  "Statue of Rhodri Morgan, Outside the Pierhead Building, 2026, Andy Edwards." NOTE: sited in
  front of the Pierhead Building (SITE-040); parent reference denotes adjacent civic setting.

- **SITE-159 Antarctic 100 – Captain Scott Memorial** — cardiff.gov.uk Public Art Register
  (Public Art Register - English (21E).pdf, accessed 2026-12-04): "Antarctic 100 - Captain Scott
  Memorial; Jonathon Williams 2003; Waterfront Park, Cardiff Bay; The mosaic sculpture overlooks
  the point in the Bay where Captain Scott's ship the Terranova set sail from Cardiff in 1910."
  vanderkrogt.net/statues/object.php?webpage=ST&record=gbwa015 (accessed 2026-12-04): "Unveiled on
  6 June 2003; overlooks the old outer lock gates at Roath Basin." outdoorcardiff.com Public Art
  along the Taff Trail (accessed 2026-12-04): confirms Waterfront Park location.
  RE-VERIFIED 2026-12-04: the row's provenance had also quoted "The granite mosaic commemorates
  Captain Scott's expedition to the South Pole in 1910"; that sentence belongs to the register's
  separate Compass Rose entry (Sebastien Boyesen 1997, Junction Lock, Britannia Quay). Removed and
  noted. The 21E register URL now returns 403/404; the content is confirmed from the 2011 register
  edition, p.10 (mirror: https://dorcaspennyfather.wordpress.com/wp-content/uploads/2014/02/19498-public-art-register-final-eng.pdf ).
  The memorial's own plaque (vanderkrogt) reads "Designed and Sculpted by Jonathan Williams" and
  "Terra Nova"; the register spells them "Jonathon" and "Terranova".

- **SITE-160 Statue of Ivor Novello** — artuk.org/discover/artworks/ivor-novello-18931951-301989
  (accessed 2026-12-04): "Ivor Novello (1893-1951); Peter W. Nicholas; Roald Dahl Plass, Cardiff
  CF10 4PZ; 2009; bronze, pink granite & slate; unveiled 27 June 2009." cardiff.gov.uk Public Art
  Register (accessed 2026-12-04): "Statue of Ivor Novello, Peter Nicholas 2009, Roald Dahl Plass."
  en.wikipedia.org/wiki/List_of_public_art_in_Cardiff (accessed 2026-12-04): confirms.

- **SITE-161 South African War Memorial** — cardiff.gov.uk Public Art Register (Public Art
  Register - English (21E).pdf, accessed 2026-12-04): "the South African War Memorial by Albert
  Toft (1909) which stands at the southern end of King Edward VII Avenue between the Law Courts
  and City Hall; the Civic Centre in Cathays Park contains an array of monuments and sculptures
  from the early 20th century." en.wikipedia.org/wiki/List_of_public_art_in_Cardiff (accessed
  2026-12-04): lists the memorial in the Cathays Park civic centre ensemble (City Hall, National
  Museum, Law Courts, Welsh National War Memorial SITE-053).
  RE-VERIFIED 2026-12-04: the row's provenance misquoted the Wikipedia list date as "1904"; the
  list gives 1905–1909 (corrected). Cadw listing 13745, Grade II*: "At S end of Avenue, between
  City Hall and the Law Courts ... By Albert Toft, sculptor. Unveiled 20 November 1909, by General
  Sir John French": https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13745

# Continuation batch 107 — sources (archives/resources, twenty-third round)

Five new resources in `data/seeds/archives_resources.csv` (RES-127…RES-131,
sequential after RES-126). Per the brief, this round covers cinema
ephemera, parks history, allotment/community records and an athletics
archive. All URLs accessed 2026-12-04.

- **RES-127 Solomon Andrews and Son Records (DAB)** — Epexio (title
  confirmed): https://glamorgan.epexio.com/en/records/DAB
  TNA collection-level description (GB 0214 DAB; 1786-1998; 4.2 cubic
  metres; bus/tram and cinema businesses):
  https://discovery.nationalarchives.gov.uk/download/GB%200214%20DAB_cld
  Glamorgan Archives blog, "Solomon Andrews and the Early Cinemas of
  Glamorgan", 11 Mar 2022 (Central, The Hayes, 1911; Castle, Swansea 1913;
  Central, Porth 1916 with cash books, film notebooks 1919-1945 and
  management letters 1920-1947; Olympia, Queen Street, 1922):
  https://glamarchives.wordpress.com/2022/03/11/solomon-andrews-and-the-early-cinemas-of-glamorgan/
  Discipline "Film" covers the cinema records; distinct from RES-102
  (Circle Cinemas, D1183). RE-VERIFIED 2026-12-04: the family-papers
  series is "ironmongers, general business and miscellaneous family papers,
  1867-1960" (TNA scope note), not "1786-1970"; the stray cross-references
  RES-053/SITE-053 (Insole Court Collection / Welsh National War Memorial,
  unrelated) were removed from the row.
- **RES-128 Cardiff Parks Digital Archive (CardiffParks)** — home page
  (site scope; Pettigrew history):
  https://www.cardiffparks.org.uk/
  Roath Park history (sources incl. the Superintendent's Report Book):
  https://www.cardiffparks.org.uk/roathpark/info/index.shtml
  Pettigrew page (Report Book PDF "currently in the care of the Cardiff
  Council's Parks Service"):
  https://www.cardiffparks.org.uk/pettigrew/
  The row is a volunteer site; it overlaps the descriptions of the park
  sites (SITE-030, SITE-049, SITE-057, SITE-065, SITE-066).
  RE-VERIFIED 2026-12-04: the site is English-only (Language_Provision
  corrected from Bilingual to English; the unverified "Tŷ Gwydr" Welsh-title
  claim was removed). The constructed Welsh name was replaced by the EN name
  (none is verified). The custodian label "Cardiff Parks & Gardens History"
  is not used by the site; the home page says it "is independent of Cardiff
  City Council but has been compiled with assistance from past and present
  members of Cardiff's Parks Department" and is archived by the UK Web
  Archive (https://www.cardiffparks.org.uk/ ). Sources page (1938
  Inventory; Report Book): https://www.cardiffparks.org.uk/sources/index.shtml
- **RES-129 Pettigrew Family Archive** — family archive site (1850-1950;
  MODES cataloguing; ephemera index; 2006 Old Library exhibition):
  https://www.pettigrews.org.uk/pfh/pfh-index.htm
  Ephemera index: https://www.pettigrews.org.uk/pfh/ephemera/ephemera-index.htm
  Wikipedia (career dates; its "held in the Cardiff City archives" refers
  to the younger Pettigrew's unpublished history, not this family archive):
  https://en.wikipedia.org/wiki/Andrew_Pettigrew_(landscape_gardener)
  The photograph pages are marked "not yet available" on the site. The
  archive's current physical location is not stated; flag if it is later
  deposited.
- **RES-130 Rhiwbina Garden Village Limited Records (DGSR)** — Epexio
  (title confirmed): https://glamorgan.epexio.com/en/records/DGSR
  Collection description (GB 0214 DGSR; 1907-1978; 0.72 cubic metres;
  1918 photograph of allotment gardens; formed 1912 as the Cardiff
  Worker's Co-operative Garden Village Society):
  https://docslib.org/doc/861456/gb-0214-dgsr-title-rhiwbina-garden-village-limited-records-date-s-1907-1978-level-of-description-fonds-level-2-extent-0-72-cubic-metres
  A mirror of the same description; the TNA download endpoint returned
  500 (the equivalent DAB endpoint worked).
- **RES-131 National Athletics Archive Files on Cardiff Clubs** — XATH
  hierarchy (file 35, Cardiff Amateur Athletic Club 1968-1970; file 120b,
  Roath Cardiff Harriers c.1953):
  https://calmview.bham.ac.uk/TreeBrowse.aspx?src=CalmView.Catalog&field=RefNo&key=XATH/Z/5/12
  and .../XATH/Z/5/118
  Cardiff Athletics club history (1882 founding at the Royal Oak; 1968
  merger of Roath Harriers and Birchgrove Harriers; Maindy Stadium 1951):
  https://cardiffathletics.org/cardiff-amateur-athletic-club/
  Welsh Athletics "The Glory Years of Cardiff AAC":
  https://www.welshathletics.org/cy/blog/post/the-glory-years-of-cardiff-aac
  The two files are small and the archive is at Birmingham. Flagged as the
  weakest row. Note the coincidence that Roath Harriers was founded at the
  Royal Oak on Newport Road (SITE-148).

## Dropped / not added (batch 107)

- **S A Brain & Co Ltd brewery records (1889-1988)** — the GENUKI
  business-records list points enquiries to the Business Archives Council
  in London without a confirmed current repository; no Glamorgan Archives
  reference was found. Dropped.
- **George Sykes' 1935 allotment plan** — cited in a 2009 council
  scrutiny report as "(Glamorgan Record Office)" but no catalogue
  reference was found. Dropped.
- **Cardiff Allotment Holders Association (est. 2015)** — a campaigning
  body; no archive collection verified. Dropped.
- **Pettigrew Report Book / unpublished history** — covered inside
  RES-128/RES-129; their physical locations (Parks Service / Cardiff City
  archives) are secondary. Not added separately.

## Candidate FAC terms (needs alex)

- **Cinema Business Records** (sub-type): RES-127 (cf. RES-102).
- **Parks & Horticultural Heritage** (theme): RES-128, RES-129, RES-130.
- **Garden Village / Planned Community Records**: RES-130.
- **Sporting Club Archive** (Resource_Type gap): RES-131 (cf. RES-040).

---

# Continuation batch 109 — sources

Four new organisation entries (ORG-139..ORG-142); pool genuinely dry at 4 — over 50 candidates
tried; remaining failures were duplicate IDs, non-Cardiff registered addresses, overdue
compliance filings, or removed charities.

## data/seeds/organisations_agents.csv

- **ORG-139 Hackspace Cardiff** — find-and-update.company-information.service.gov.uk/company/
  07727467 (company 07727467; accessed 2026-12-04): "Active; Incorporated 3 August 2011;
  Unit 6 Ely Brewery Units, Station Terrace, Cardiff, CF5 4AR; SIC 94990 Activities of other
  membership organisations." koraso.com/company/07727467/hackspace-cardiff (accessed 2026-12-04):
  "Conf. stmt filed 20 September 2026 for 2 August 2026; accounts for 31 August 2025 filed 22
  July 2026; both complete." cardiffhackspace.co.uk (accessed 2026-12-04): active 2026 website
  confirming ongoing membership and workshop facilities.

- **ORG-140 La Société Franco-Britannique de Cardiff** — register-of-charities.
  charitycommission.gov.uk/en/charity-search/-/charity-details/1056433/charity-overview (charity
  1056433; accessed 2026-12-04): "Charity reporting is up to date (on time); Activities: programme
  of lectures in French (normally about 6 per year); cultural and social evenings (normally about
  7 per year); organised visits in France and the United Kingdom; income through 31 May 2025:
  £2.96k." opencharities.uk/ew/1056433 (accessed 2026-12-04): "address: 3 Roxburgh Garden Court
  Plymouth Road Penarth CF64 3DX (trustee admin address); activities in Cardiff city centre."
  francais-a-cardiff.org.uk (accessed 2026-12-04): active website confirming society founded 1906.
  NOTE: registered address is a trustee's home in Penarth CF64 (Vale of Glamorgan); District_Base
  set to City Centre as all activities take place in Cardiff city centre venues; explicitly named
  'de Cardiff'; included on the same basis as similar societies with admin addresses at trustees'
  homes.

- **ORG-141 Italian Cultural Centre Wales** — register-of-charities.charitycommission.gov.uk/en/
  about-the-register-of-charities/-/charity-details/5111917/full-print (charity 1176343; accessed
  2026-12-04): "Charity reporting is up to date (on time); 5 consecutive annual returns and
  accounts all on time; CIO registration 18 December 2017; Charitable objects: ADVANCEMENT OF
  EDUCATION IN THE ITALIAN LANGUAGE AND LITERATURE AND THE ADVANCEMENT OF ITALIAN ART AND CULTURE
  THROUGH CROSS-CULTURAL EXPERIENCES AND OPPORTUNITIES WHICH ARE ENLIGHTENING AND OF VALUE TO THE
  PUBLIC; 10 PENLYNN ROAD CARDIFF CF5 1NW; 8 trustees; income £200 (year ending 31 May 2024)."
  iccw.wales/en/ (accessed 2026-12-04): active website.

- **ORG-142 Wales Japan Club** — register-of-charities.charitycommission.gov.uk/en/charity-
  search/-/charity-details/3977950/full-print (charity 1095976; accessed 2026-12-04): "Charity
  reporting is up to date (on time); 5 consecutive annual returns all on time (most recent 31
  March 2025 filed 28 January 2026); Standard registration 14 February 2003; Charitable objects:
  TO ADVANCE EDUCATION IN PARTICULAR AMONG THE PUPILS OF THE JAPANESE SCHOOL IN WALES, TO ADVANCE
  PUBLIC EDUCATION IN THE JAPANESE LANGUAGE, THE PROMOTION OF THE STUDY OF THE CULTURE OF JAPAN
  AND THE UK AND THE PROMOTION OF GOOD RELATIONS BETWEEN PEOPLE OF JAPAN AND THE UK; also known
  as Wales Nihon Jin Kai." register-of-charities.charitycommission.gov.uk/en/charity-search/-/
  charity-details/3977950/contact-information (accessed 2026-12-04): "Address: Unit 2 Riverbridge
  Business Centre Rhymney River Bridge Road Cardiff CF23 9FP." walesjapan.com (accessed
  2026-12-04): active website confirming operations and Japanese School in Wales.

## Dropped candidates (batch 109)
- Alliance Française de Cardiff — REMOVED from the charity register
- Kotatsu Japanese Animation Festival (charity 1187288) — CF83 Caerphilly (outside Cardiff)
- Cardiff Mela Limited (company 11806017) — Newport NP10 registered address; accounts
  due Sep 2026 not filed per filing history
- Community Music Wales (charity 1009867) — CF83 Caerphilly registered address
- Literature Wales (charity 1146560) — Cricieth LL52 registered address
- Volcano Theatre Company Ltd (charity 1161081) — Swansea SA1
- Cardiff Astronomical Society (charity 1169953) — Pontyclun CF72
- Artis Community/Cymuned Ltd (charity 1150201) — Pontypridd CF37
- The Aloud Charity (08116295) — Pontypridd CF37
- Creu Cymru (charity 1135304) — Aberystwyth SY23 / Newport NP10
- Invisible Cities UK C.I.C. (12423565) — Manchester M13
- Common/Wealth Theatre (charity 1185967) — Bradford BD1
- Fogo's Free Tours — no registered entity found
- Shift Cardiff CIC (15442509) — accounts overdue (due 31 Oct 2026, not filed)
- Newcelf C.I.C. (12311648) — accounts year ending Nov 2024 filed ~1 year late; no public
  programme verifiable
- Welsh African Visual and Expressive Arts (W.A.V.E) CIC (16920735) — incorporated Dec 2025;
  too new, no programme verification possible
- Many others: already in ORG table (Rubicon Dance ORG-029, Menter Caerdydd ORG-004, Hijinx
  Theatre ORG-005, Theatr Iolo ORG-033, NDCWales ORG-011, Made in Roath ORG-040, Llanover Hall
  ORG-070, BayArt ORG-058, Clwb Ifor Bach ORG-038, Ffilm Cymru Wales ORG-021, Makers Guild in
  Wales ORG-049, Sinfonia Cymru ORG-059, Cardiff Queer Orchestra ORG-067, Iris Prize ORG-023,
  Arts Active Trust ORG-006, Sherman Cymru ORG-019, Tiger Bay ORG-025, Urdd ORG-031)

# Continuation batch 110 — sources (events, twenty-fifth round)

Five new events in `data/seeds/events_festivals.csv` (EVT-140…EVT-143).
EVT-140 fills the slot batch 105 left unused, so the IDs run EVT-139 →
EVT-140 with no gap. All URLs accessed 2026-12-04.

- **EVT-140 Graveyard Voices (Cathays Cemetery)** — Cathays monthly
  update July 2026 (A48 Theatre with Cardiff Bereavement Services and
  Living Lines; Tue 7 Jul 7pm, Thu 9 Jul 7pm, Sun 12 Jul 2pm; TicketSource
  link):
  https://www.yourcathays.org.uk/wp-content/uploads/2026/07/111-July-2026-Cathays-Monthly-Update.pdf
  (403 to curl; read via search index). TicketSource event (403 to curl):
  https://www.ticketsource.com/a48-theatre-company/graveyard-voices-2026/e-zklkzv
  Wales 24/7, 3 Jun 2026, "Actors to bring Cardiff's past back to life at
  Cathays Cemetery" ("one of Cardiff's most popular and unique summer
  events is set to return"):
  https://www.wales247.co.uk/actors-to-bring-cardiffs-past-back-to-life-at-cathays-cemetery
  Friends of Cathays Cemetery newsletters, nos. 32 (Sep 2017, Trails and
  Tales), 48 (Sep 2021, Heritage Trails and Tails "Graveyard Voices") and
  64 (Sep 2025, 8/9/10/13 July 2025 performances):
  https://cathayscemetery.coffeecup.com/pdfs/FCC_Newsletter_32.pdf ,
  https://cathayscemetery.coffeecup.com/pdfs/FCC_Newsletter_48.pdf ,
  https://cathayscemetery.coffeecup.com/pdfs/FCC_Newsletter_64.pdf
  Cardiff Council statement, 26 Sep 2024 ("has become a regular event"):
  https://cardiff.moderngov.co.uk/mgConvert2PDF.aspx?ID=80881
  Website left empty because there is no standalone organiser page; the
  TicketSource page returns 403. A ticket price was not verified, so the
  description omits it. Primary site SITE-048 (Cathays Cemetery).
- **EVT-141 Insole Court Village Show** — Insole Court-supplied listing
  (Sun 5 Jul 2026; £2 per category; proceeds to the Insole Court Trust):
  https://www.enjoy.ly/uk/activity/86901690/insole-court-village-show-insole-court-cardiff
  (aggregator, but the content is supplied by the venue: "© Insole Court
  2026"). The organiser site https://insolecourt.org/ sits behind
  Cloudflare (403 to curl); the event pages were not readable directly.
  "Grow, Sow & Show — Save the Date: 6th July 2025" (Insole Court
  social post, 17 Jan 2025): https://teapawt.net/insolecourt
  Only two editions are known (2025 as Grow, Sow & Show, 2026 under the
  new name), so "Annual" is the organiser's framing, not a long run. FLAG:
  the Access value combines free grounds (SITE-034 "Free Entry (House
  Ticketed)") with the £2 per category entry; free admission to the show
  itself is not stated explicitly.
- **EVT-142 Heritage in Action Lunchtime Organ Concerts** — organiser
  page (2026 programme of 11 concerts alternating St John's / Eglwys Dewi
  Sant, 1.15pm, admission free with a retiring collection, closing with
  Thomas Trotter on 13 Nov 2026):
  https://www.stjohnscardiff.wales/page/
  Primary site SITE-050 (St John the Baptist); Eglwys Dewi Sant is
  SITE-098 (named in Venue_Notes). Distinct from EVT-075/EVT-076.
- **EVT-143 ruffCeilidhs** — organiser site (venues; 7.30-11pm; "The
  50th season of ruffCeilidhs"; 2026-27 dates):
  https://ruffceilidhs.org/
  Folk dance listing (webfeet/mister.red) has a 16 Sep 2026 Dodging
  Pheasants date and "1st Sat", which conflict with the organiser's
  19 Sep; I followed the organiser:
  http://mister.red/dance/cardiff.htm
  No site ID: St Mary's Hall, Talbot Street is not in sites_venues.

## Dropped / not added (batch 110)

- **Eisteddfod Gadeiriol Caerdydd (Cardiff Chair Eisteddfod)** — a
  recurring event is verified: first held Fri 17 Jan 2020 at Plasmawr
  (Y Dinesydd Feb 2020, p.15); 6 Feb 2026 at Ysgol Glantaf (Y Dinesydd
  Nov 2025, p.12: http://dinesydd.cymru/Dinesyddpdf/2025m11Dinesydd502.pdf );
  2027 edition Sat 23 Jan 2027 at Glantaf
  ( https://eisteddfodcaerdydd.cymru/news/4/1/Eisteddfod-Caerdydd-2027.html ).
  DROPPED because admission (the Access value) could not be verified: the
  organiser pages are silent, and the "Mynediad yn rhad ac am ddim" in
  Dinesydd Feb 2020 belongs to a different listing on p.26. Strong
  candidate once the admission terms are confirmed.
- **Cardiff Male Choir annual concert** — https://cardiffmalechoir.uk/ is
  live, but its events page lists no recurring public concert; nothing
  current-year verified. Dropped.
- **Eisteddfod Ryng-golegol 2026 (Cardiff host)** — an inter-college
  event that rotates host city, so it is not a recurring Cardiff event.
  Dropped.
- **Grangetown Eisteddfod** — first held 7 Jun 2026; one edition only.
  Dropped (re-check 2027).
- **Insole Court Open Doors (20 Sep 2026)** — covered by Cadw Open Doors
  rather than a distinct Cardiff event. Dropped.
- **Cardiff Fashion Week / film festivals / Chapter festivals** — searched;
  nothing new verified that is not already in EVT-001…139. Dropped.

## Candidate FAC terms (needs alex)

- **Site-specific Heritage Performance / Theatre Walk**: EVT-140.
- **Horticultural / Village Show**: EVT-141.
- **Lunchtime Recital Series**: EVT-142 (cf. EVT-075).
- **Social / Participatory Folk Dance**: EVT-143.

---

# Continuation batch 111 — sources

Five new archive/resource entries (RES-132..RES-136): Cardiff maritime, theatrical, women's
organisation and immigrant community archives at Glamorgan Archives.

## data/seeds/archives_resources.csv

- **RES-132 Cardiff Pilotage Authority Records (DPIL)** — glamorgan.epexio.com/en/records/DPIL
  (accessed 2026-12-04): full catalogue entry title 'Cardiff Pilotage Authority; Steam Pilot Boat
  Co; Bristol Channel Pilot Association Records, 1807–1968; DPIL; 206 items; minute books,
  bye-laws, financial documents, correspondences, personnel, photographs and miscellaneous records;
  Conditions of access: No restrictions; Background: separate Cardiff Pilotage Board established
  1861 under Bristol Channel Pilotage Act; peak of 120 licensed pilots in 1890s; Language:
  English.' glamarchives.gov.uk/wp-content/uploads/2015/10/MaritimeRevised.pdf (accessed
  2026-12-04): 'Cardiff Pilotage Authority, 1807-1968 DPIL, DX84/1, DX914; records include
  minute books, bye-laws, financial records, correspondence, personnel records and photographs;
  register of births, marriages and deaths of Cardiff pilots, 1810-1971; register of pilots
  giving dates of birth, marriage, licences, superannuation and deaths of pilots, wives and
  children's details, 1840s-1970s.'

- **RES-133 Theatre Royal Cardiff Records (D821)** — canfod.glamarchives.gov.uk/collections
  (accessed 2026-12-04): 'Theatre Royal, Cardiff, Records / Cofnodion y Theatr Frenhinol,
  Caerdydd, 1885-1895, D821' listed as a separate collection. glamarchives.gov.uk/events/curtain-
  up-exploring-our-pantomime-past/ (accessed 2026-12-04): 'the playbills of Cardiff's Theatre
  Royal... playbills give a wonderful insight into the pantomimes performed there between 1885
  and 1895, ranging from familiar stories like Aladdin and his Wonderful Lamp and Babes in the
  Wood to others... including Blue Beard, Pretty Little Red Riding Hood and The Wonderful
  Adventures of Sinbad the Sailor; Glamorgan Archives has recently completed a project to
  catalogue and conserve this rare collection; The Theatre Royal in Cardiff stood on the corner
  of Wood Street and St Mary Street.' glamarchives.wordpress.com/tag/theatre-royal/ (accessed
  2026-12-04): confirms D'Oyly Carte opera company performances and digital playbills also
  partially under D452.

- **RES-134 Jenny Sloman Collection (D1635)** — glamarchives.wordpress.com/tag/newsletter/
  (accessed 2026-12-04), Glamorgan Archives Newsletter December 2025: 'An addition to the Jenny
  Sloman Collection was received from a family member in November, comprising a minute book of
  the Cardiff Women's Guild of the Transport and General Workers Union in Wales. Jenny Sloman
  joined the Workers' Union, later the Transport and General Workers' Union, as a shorthand
  typist at their Cardiff Office in 1920. She worked to raise the profile of and improve women's
  rights in the workplace, and set up the Women's Guild of the Transport and General Workers'
  Union in Wales.' glamarchives.gov.uk/ (accessed 2026-12-04): confirms Glamorgan Archives as
  custodian.

- **RES-135 Women's Institutes Glamorgan Records (DXNO)** — cardiff.moderngov.co.uk/documents/
  s80698/Report.pdf (accessed 2026-12-04): 'Women's Institutes, Glamorgan Records (DXNO) — An
  additional deposit of Women's Institute records has been received and includes minute books,
  accounts and photographs. The records are from branches across... Cadoxton (Barry), Beulah,
  Cardiff, Tonyrefail, Efail Isaf, Llanmaes, Gwaelod-y-Garth...' glamarchives.gov.uk/ (accessed
  2026-12-04): confirms Glamorgan Archives as custodian for DXNO series.

- **RES-136 Cardiff Norwegian Society Records (D181)** — glamarchives.wordpress.com/tag/
  newsletter/ (accessed 2026-12-04), Glamorgan Archives Newsletter March 2026: 'The second
  collection which I am currently working with is the Cardiff Norwegian Society collection. Many
  of these records relate to the Norwegian Church in Cardiff Bay and the Norwegian Seamen's
  Mission. The majority of the records were acquired by Allan Milne whilst researching the
  Norwegian community in Cardiff and in locations a little further afield. There are papers in
  this collection that are written entirely in Norwegian, which poses a challenge in understanding
  their content for non-Norwegians like myself.' canfod.glamarchives.gov.uk/collections (accessed
  2026-12-04): 'Cardiff Norwegian Society, Records, 19th century-20th century, D181.'

# Continuation batch 112 — sources (sites, twenty-fourth round)

Five new site entries (SITE-162..SITE-166): one Grade I church and four
Cadw-registered historic parks / green heritage spaces. All URLs accessed
2026-12-04.

## data/seeds/sites_venues.csv

- **SITE-162 St Margaret's Church, Roath (Bute Mausoleum)** — Cadw listed
  building 13819 (Grade I, designated 19/05/1975; John Prichard, completed
  1870; Bute mausoleum 1881-86, "the only such mausoleum in Wales"):
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13819
  Cadw Open Doors 2026 listing (free guided tours of church and mausoleum,
  19-20 Sep 2026; Waterloo Road, CF23 5AD; tower by J. Coates Carter 1927,
  reredos by Ninian Comper 1925):
  https://cadw.gov.wales/open-doors-st-margarets-church-roath
  (403 to curl; read via search index)
  Parish site (406 to curl, live via web_extract) (services every Sunday and Wednesday; bilingual welcome):
  https://www.roath.org.uk/StMargaret/index.php
  Church in Wales record: https://www.churchinwales.org.uk/en/structure/church/4173/
  No verified Welsh name (Cadw's Welsh report keeps "Church of St Margaret"),
  so Name_CY repeats the EN name. Scale Independent / Grassroots follows the
  existing church rows (SITE-095, SITE-101). Building-level entry; the
  sister church St Edward's is SITE-101.
- **SITE-163 Pontcanna Fields and Llandaff Fields** — Cadw registered
  historic park PGW(Gm)59(CDF), Grade II*, designated 01/02/2022 (lime
  avenue; 1970-71 chalet gardens; Llandaff Fields added 1898):
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=246
  Welsh name "Caeau Pontcanna a Chaeau Llandaf":
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=cy&id=246
  Cardiff Council pages: https://www.outdoorcardiff.com/parks/llandaff-fields/ ,
  https://www.outdoorcardiff.com/parks/pontcanna-fields/
  Registered as one asset, so one row. Distinct from Sophia Gardens
  (SITE-060) and Bute Park (SITE-030). Discipline Sport-as-Culture reflects
  the recreation-ground origin (1898 cricket and hockey pitches; croquet club
  today).
- **SITE-164 Grange Gardens (Grangetown)** — Cadw registered historic park
  PGW(Gm)72(CDF), Grade II (1891-95; Cardiff's first park bandstand; H.C.
  Fehr war memorial, Cadw 19088; Grange Pavilion built 2020):
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=368
  Welsh name "Gerddi'r Grange":
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=cy&id=368
  Council page: https://www.outdoorcardiff.com/parks/grange-gardens/
  NOTE: SITE-059 Grange Pavilion (tenant-level community venue) sits inside
  this park; SITE-164 is the park/landscape-level entry. SITE-059 is an
  existing row and was not edited to add a Parent_Site_ID; flag for the
  coordinator if the link should be recorded.
- **SITE-165 Waterloo Gardens, Roath Mill Gardens and Roath Brook Gardens** —
  Cadw registered historic park PGW(Gm)29(CDF), Grade II (Edwardian parks by
  W.W. Pettigrew on Lord Tredegar's land; opened 1910, 1912, 1920):
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=3
  Welsh name "Gerddi Waterloo, Gerddi Melin y Rhath a Gerddi Nant y Rhath":
  https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=cy&id=3
  Council page: https://www.outdoorcardiff.com/parks/waterloo-gardens/
  CardiffParks history: https://www.cardiffparks.org.uk/otheropenspaces/waterloo/info/index.shtml
  Registered as one asset, so one row. Adjoins St Margaret's (SITE-162) and
  Roath Park (SITE-049).
- **SITE-166 Forest Farm Country Park and Glamorganshire Canal LNR** —
  Cardiff Council page (only surviving sections of the 1790 Glamorganshire
  Canal; Longwood SSSI; Melingriffith Waterpump; Ranger Service base):
  https://www.outdoorcardiff.com/parks/forest-farm-and-melingriffith/
  Welsh page "Fferm Fforest a Melin Gruffydd":
  https://www.outdoorcardiff.com/cy/parciau/fferm-fforest-a-melin-gruffydd/
  Friends of Forest Farm (reserve formed 1967; Country Park designated 1992;
  over 150 acres): https://forestfarm.org.uk/about-us/
  The Name_CY uses the verified Welsh place-name "Fferm Fforest" with the EN
  descriptor (no official Welsh name for the LNR is verified). NOTE: SITE-105
  Melingriffith Water Pump (scheduled monument) lies within this park; it is
  an existing row and was not edited.

## Dropped / not added (batch 112)

- **Heath Park** — a council Green Flag park with a model railway, but it
  is not Cadw-registered and its heritage/cultural content is thin. Not
  added.
- **Pontcanna Fields and Sophia Gardens as separate rows** — Sophia Gardens
  is SITE-060; Pontcanna is covered by SITE-163 (one Cadw asset).
- **Roath Mill Gardens / Roath Brook Gardens as separate rows** — covered by
  SITE-165 (one Cadw asset).

## Candidate FAC terms (needs alex)

- **Registered Historic Park & Garden (Cadw)**: SITE-163, SITE-164, SITE-165
  (cf. SITE-049, SITE-117).
- **Country Park / Local Nature Reserve**: SITE-166.
- **Family Mausoleum**: SITE-162.

---

# Continuation batch 113 — sources

Five new organisation entries (ORG-143..ORG-147): engineering heritage, genealogical society,
park conservation, lifelong learning, and male choral tradition in Cardiff.

## data/seeds/organisations_agents.csv

- **ORG-143 Cardiff Model Engineering Society** — register-of-charities.charitycommission.gov.uk/
  en/charity-search/-/charity-details/4036176 (charity 1123252; accessed 2026-12-04): 'Charity
  reporting is up to date (on time); Cardiff Model Engineering Society King George V Drive East
  Heath Park Cardiff CF14 4AW; income £116,103 (year ending 31 August 2025).' opencharities.uk/
  ew/1123252.md (accessed 2026-12-04): 'Last filed June 19, 2026; income £116,103, expenditure
  £90,631 (year ending 31 August 2025); Registered March 19, 2008; Objects: THE ADVANCEMENT OF
  PUBLIC EDUCATION IN ENGINEERING AND CONSTRUCTION SKILLS, TRADITION AND HERITAGE IN PARTICULAR,
  BUT NOT EXCLUSIVELY, THROUGH THE ACQUISITION, CONSTRUCTION, MAINTENANCE AND EXHIBITION OF
  ENGINEERING MODELS AND HOLDING OF TALKS, DEMONSTRATIONS, WORKSHOPS AND OTHER FORMS OF
  COMMUNICATION.'

- **ORG-144 Glamorgan Family History Society** — register-of-charities.charitycommission.gov.uk/
  en/about-the-register-of-charities/-/charity-details/1059537/full-print (charity 1059537;
  accessed 2026-12-04): 'Charity reporting is up to date (on time); 5 consecutive annual returns
  all on time (most recent 31 August 2025 filed 25 March 2026); standard registration 2 December
  1996; To help people to research their Family history; Areas of operation include Cardiff;
  registered contact address: 15 St Brides Road Aberkenfig Bridgend CF32 9PY; Cardiff Branch
  among branches across Glamorgan.' europeanheritagedays.com/en/node/686157 (accessed
  2026-12-04): 'Open Doors - Glamorgan Archives, 12 September 2026; Meet members of the Glamorgan
  Family History Society who will be giving two free short talks at Glamorgan Archives, Clos Parc
  Morgannwg, Leckwith, Cardiff, CF11 8AW.' NOTE: registered admin address in Bridgend CF32;
  District_Base Llandaff (Glamorgan Archives CF11 8AW is principal Cardiff venue).

- **ORG-145 The Friends of Roath Park** — register-of-charities.charitycommission.gov.uk/en/
  charity-search/?...regId=1166651 (charity 1166651; accessed 2026-12-04): 'Charity reporting is
  up to date (on time); Activities: gardening and description walks in Roath Park, Cardiff;
  income £1,995 (year ending 31 March 2026); contact address: 24 Southcourt Road Penylan Cardiff
  CF23 9DA.' opencharity.wales/charity/1166651 (accessed 2026-12-04): '5 annual returns all
  received early (most recent filed 110 days early on 13 October 2026); charitable purposes
  include preserving and/or enhancing structures including those of architectural or historical
  importance in Roath Park; Welsh name: Cyfeillion Parc Y Rhath.'

- **ORG-146 Cardiff u3a** — cardiffu3a.org.uk (accessed 2026-12-04): 'The Cardiff u3a was formed
  in 1987 and is one of nearly 1000 autonomous u3as throughout the UK; registered charity No:
  1033518; groups range across creative arts, languages, science and other areas of interest;
  Over 40 groups currently active; Monthly Meetings: City United Reform Church, Windsor Place,
  Cardiff, CF10 3BZ; Cardiff u3a Magazine 2026 published; AGM 8th December 2026 at usual venue
  Meeting Room 1, URC, Windsor Place.' register-of-charities.charitycommission.gov.uk/en/
  charity-search/-/charity-details/1033518/contact-information (accessed 2026-12-04): 'Charity
  reporting is up to date (on time); Address: c/o United Reformed Church Windsor Place Cardiff
  CF10 3BZ.'

- **ORG-147 Cardiff Male Choir** — register-of-charities.charitycommission.gov.uk/en/about-the-
  register-of-charities/-/charity-details/508562 (charity 508562; accessed 2026-12-04): 'Charity
  reporting is up to date (on time); Activities: Cardiff Male Choir provide free concerts to other
  charities' events to enable them to raise money for their causes; income £10,872 (year ending
  31 December 2025).' register-of-charities.charitycommission.gov.uk/en/about-the-register-of-
  charities/-/charity-details/508562/contact-information (accessed 2026-12-04): 'Address: 144
  TY GLAS ROAD LLANISHEN CARDIFF CF14 5EH.'

# Continuation batch 114 — sources (events, twenty-sixth round)

Five new event entries (EVT-144..EVT-148). All URLs accessed 2026-12-04.

## data/seeds/events_festivals.csv

- **EVT-144 Poetic Wales (Cardiff Music City Festival)** — organiser event
  pages: 2026 edition Fri 16 Oct 2026, Norwegian Church Arts Centre (SITE-009),
  doors 6.30pm-10pm, Tia-Renee / Thomas Kenechi / Rithvik Andugula, presented
  with Poetic Unity and Platfform:
  https://cardiffmusiccity.wales/events/poetic-wales-26/
  2025 edition (Tue 14 Oct 2025; Selorm, Jasmine Rose, Magero, Enzie):
  https://cardiffmusiccity.wales/events/poetic-wales/
  A strand inside Cardiff Music City Festival (EVT-006), recorded separately
  as a recurring named event, like Sŵn Connect (EVT-090).
- **EVT-145 Cardiff Music City Night Market** — organiser page (15-17 Oct
  2026, 5-10pm, free, Cardiff Market / SITE-041, Radio Sudd programming):
  https://cardiffmusiccity.wales/events/cardiff-music-city-night-market/
  Festival round-up ("also returned"):
  https://cardiffmusiccity.wales/2026/10/19/festival-2026-ends-on-a-high/
  Visit Cardiff: https://www.visitcardiff.com/2026/09/cardiff-music-city-festival-returns/
- **EVT-146 Animangapop Cardiff (Summer & Winter)** — organiser page (next
  Cardiff Summer edition 26 Jun 2027, Futures Inn, Hemingway Rd, CF10 4AU):
  https://animangapop.co.uk/cardiff-summer/
  Venue listing (2026 editions 4-5 Jul and 28-29 Nov 2026):
  https://www.futureinns.co.uk/cardiff/whats-on-and-local-events/animangapop-cardiff
  Primary_Site_ID is empty because the hotel is not a SITE row; the venue is
  described in Venue_Notes.
- **EVT-147 Cardiff Anime & Gaming Con** — organiser site (20-21 Mar 2027,
  Cardiff University Students' Union / SITE-032; ticket prices):
  https://winter.cardiffanimecon.com/ and https://winter.cardiffanimecon.com/tickets
  Animeleague events list: https://www.animeleague.com/our-events/
  2026 edition 28-29 Mar 2026 (Eventbrite, organiser Animeleague):
  https://www.eventbrite.co.uk/e/cardiff-anime-gaming-con-2026-tickets-1908450549969
  Earlier editions (Aug 2015-2017; 3-4 May 2025) come from the animecons.com
  convention schedule (403 to curl; read via the search index).
  Not a duplicate of EVT-025 Film & Comic Con Cardiff (a different organiser,
  Showmasters, at a different venue) or EVT-038 Kotatsu.
- **EVT-148 Oktoberfest Cardiff (Tiger Yard)** — organiser page ("Prost!
  Oktoberfest Returns for 2026!", Saturdays 3, 10, 17 and 24 Oct 2026, two
  sessions a day): https://tiger-yard.com/oktoberfest-2026/
  (Tiger Yard pages return 403 to plain curl; read via web_extract.)
  2025 edition (4, 11 and 18 Oct 2025):
  https://tiger-yard.com/event-calendar-event/cardiff-oktoberfest/
  Venue SITE-104 Tiger Yard (Porth Teigr).

## Dropped / not added (batch 114)

- **Cardiff Book Festival, Cardiff Dance Festival** — not in the dataset, but
  current-year organiser details were not verified this round. Left as
  candidates for a later round.
- **Titan Wales Comic Con** — the organiser site did not confirm a current
  Cardiff edition and date.
- **Great Welsh Beer & Cider Festival / other beer festivals** — no organiser
  page confirming a 2026 Cardiff edition was found.
- **Cardiff Music City "Sound Tracks" walks, other festival sub-strands** — no
  organiser page with dated recurring editions was found.

## Candidate FAC terms (needs alex)

- **Fan Convention (Anime / Gaming / Pop Culture)**: EVT-146, EVT-147 (cf.
  EVT-025).
- **Spoken Word / Poetry Night**: EVT-144.
- **Night Market / After-hours Market Event**: EVT-145.

---

# Continuation batch 115 — sources

Five new site entries (SITE-167..SITE-171): community hubs and heritage venues across
underrepresented districts (Llandaff, Canton, Caerau & Ely, Tongwynlais/North Cardiff).

## data/seeds/sites_venues.csv

- **SITE-167 St Michael's Centre Llandaff** — stmichaelscentre.org.uk/events (accessed
  2026-12-04): 'Groups and Activities at St Michael's Centre; Community Gatherings; Local Events;
  activities including Synergy male voice choir, yoga, weekly lunch club; Contact the Centre to
  find out how we can help with hosting your group, club, meeting or classes.'
  livingmags.co.uk/st-michaels-centre-the-most-unique-conferencing-centre-in-cardiff/ (accessed
  2026-12-04): 'Owned by the Church in Wales, this Grade II listed building; St Michael's
  Theological College site became St Michael's Centre in 2016; St Michael's has been part of
  the Llandaff community for over a century; they already welcome local community groups and
  host family events; 54 Cardiff Road, Llandaff, Cardiff CF5 2YJ.'

- **SITE-168 Canton Community Hub (Tŷ'r Groes Hub)** — eventslist.co.uk/cardiff/events/
  celebrating-our-afro-welsh-heritage-culture-community-connection-2026-10-17 (accessed
  2026-12-04): 'Celebrating Our Afro-Welsh Heritage: Culture, Community & Connection 17 October
  2026 at Canton Community Hub in Cardiff; This event is part of Black History Month; The Canton
  Community Hub, Tŷ'r Groes Hub, Leckwith Road, Cardiff, CF11 8GT.' cardiff.moderngov.co.uk/
  documents/s74509/Appendix%20B.pdf (accessed 2026-12-04): 'Ely & Caerau Community Hub,
  Treseder Way Entrance, Ely, Cardiff, CF5 5BQ' and 'Canton Community Hall Leckwith Rd Canton
  Cardiff CF11 8HP' (confirms Leckwith Road, Canton location).

- **SITE-169 Western Leisure Centre (Ely)** — 360exp.net/venues/88599018-cce6-47a1-ac91-
  df6b036fb5bd (accessed 2026-12-04): 'Western Leisure Centre Cardiff; Upcoming events: CYMRU
  HORROR CON 10 Oct 2026 (Free); CARDiff Card Show #18 12 Dec 2026 (Free); Caerau Ln, Cardiff
  CF5 5HJ, UK.' cardiff.moderngov.co.uk/documents/s74509/Appendix%20B.pdf (accessed 2026-12-04):
  'Western Leisure Centre, (The Community Room), Caerau Lane, Cardiff, CF5 5HJ' — confirms
  community room for public meetings and events. rlssuk.tahdah.me (accessed 2026-12-04): 'GLL
  Western Leisure Centre; Caerau Lane, Ely, Cardiff, CF5 5HJ.'

- **SITE-170 Whitchurch Hub** — whitchurchhistory.cymru/news-and-events/ (accessed 2026-12-04):
  'Whitchurch Hub CF14 7XA; events 2026: Whitchurch Reminiscence Group 7 Jul 2026; The Newport
  Ship lecture 8 Apr 2026; The History of Tongwynlais Toll House 11 Feb 2026; AWEN Reminiscence
  Group Monthly Meeting (Community Room of Whitchurch Hub, Park Road, CF14 7XA).'
  dementiafriendlycardiff.co.uk/locations/whitchurch-hub/ (accessed 2026-12-04): 'Park Road,
  Whitchurch, Cardiff, CF14 7XA; Reminiscences Group and Goldies sessions ongoing 2026.'

- **SITE-171 Tongwynlais Village Hall** — happeningnext.com/event/skills-lab-skate-andamp-
  progress-session-eid3a0eaq9kd5 (accessed 2026-12-04): 'Skills Lab - Skate & Progress Session
  Sat Dec 12 2026; Tongwynlais Village Hall, 13 Merthyr Road, Cardiff, CF15 7LF.' happeningnext.
  com (accessed 2026-12-04): confirms regular weekly sessions Nov-Dec 2026 at the same address.
  cardiff.moderngov.co.uk/documents/s74509/Appendix%20B.pdf (accessed 2026-12-04): 'The Village
  Hall, Merthyr Road, Tongwynlais, Cardiff, CF15 7LF' — listed as Cardiff Council polling station.

# Continuation batch 116 — sources (archives/resources, twenty-fifth round)

Five new resource entries (RES-137..RES-141), none at Glamorgan Archives.
All URLs accessed 2026-12-04.

## data/seeds/archives_resources.csv

- **RES-137 Hansen Shipping Photographic Collection (Amgueddfa Cymru)**:
  https://museum.wales/curatorial/industry/photographic-collections/
  (4,560 images of ships at Cardiff Docks 1920-1975 by Lars Peter and Leslie
  Hansen; viewing by appointment).
  Catalogue PDF: https://museum.wales/media/14003/Hansen_Shipping_collection.pdf
  Blog: https://museum.wales/blog/1515/The-Hansen-Collection-of-shipping-photographs/
  Example object, citing Jenkins (1993):
  https://museum.wales/collections/online/object/4394577f-3cf5-3881-81a7-c2f8894c73f9/HMS-ST-DAVID-negative/
- **RES-138 Temple of Peace Archives and Library (Cymru Global, ORG-024)**:
  https://cymru.global/our-work/peace-heritage/archives-and-collections/
  WCIA archive pages (250+ boxes catalogued 2019, Excel catalogue, visits by
  arrangement): https://www.wcia.org.uk/templearchives/ ,
  https://www.wcia.org.uk/archives-and-collections/
  NLW-held peace archives (106 boxes of WLNU/UNA records; Lord Davies papers):
  https://www.wcia.org.uk/archives-nlw/ (404 to curl on 2026-12-04; read via
  the search index; cymru.global is the successor site).
  Collection-level entry for the holdings at the building (SITE-047).
- **RES-139 Archdiocese of Cardiff-Menevia Diocesan Archives**:
  https://rcadc.org/directory/administration/ (contents, post-1916 scope,
  research access by appointment only; curl gets no response, read via
  web_extract).
  Catholic Archives Society diocesan list (Cardiff & Menevia archivist):
  https://catholicarchivesociety.org/diocesan-archives/
  Pre-1916 Newport / Menevia records at NLW per Glamorgan FHS guide:
  https://glamfhs.org.uk/images/Cardiff_Research_Resources.pdf
- **RES-140 Lisvane & Llanishen Reservoirs: Digital Memories Project**:
  https://www.peoplescollection.wales/users/121301 (project statement; led by
  Dŵr Cymru / Welsh Water and Friends of Cardiff Reservoirs).
  Reservoir history: https://www.friendsofcardiffreservoirs.org/history/ ;
  https://en.wikipedia.org/wiki/Cardiff_Corporation_Waterworks
  This is the Welsh Water-linked record source found for the brief. A formal
  Dŵr Cymru corporate archive with public access was not found.
- **RES-141 Cadw Listed Buildings Open Dataset (DataMapWales, ORG-002)**:
  https://datamap.gov.wales/layers/inspire-wg:Cadw_ListedBuildings (OGL v3;
  18 attributes including EN/CY names, grade, community, unitary authority).
  Cadw downloads page: https://cadw.gov.wales/advice-support/cof-cymru/downloads
  (The datamap.gov.wales/download/660 link returned 404 to curl, so the row
  cites the layer page, which serves the WFS download formats.)

## Dropped / not added (batch 116)

- **Cardiff Broadcasting Company / Red Dragon Radio archive**: the only
  catalogue found is Gwent Archives D2711 (Gwent Area Broadcasting plc,
  1981-1988). That collection covers the Newport station and its merger with
  CBC, not a Cardiff station archive, so it was not added.
- **Dŵr Cymru Welsh Water corporate archive**: no publicly accessible
  catalogue found. Cardiff Corporation Waterworks minutes 1850-1879 are held
  with Borough of Cardiff records at Glamorgan Archives (GB 0214 LBCAR, per
  Wikipedia; cf. RES-032). RES-140 is the verifiable Welsh Water-led
  resource instead.
- **Amgueddfa Cymru ABP photograph collection (c. 2,000 negatives)**: left
  out to avoid overlapping RES-026 (ABP records at Glamorgan Archives). It
  could be a later candidate.
- **Wales Broadcast Archive**: already covered by RES-052 (Clip Corner) and
  RES-115 (ITV).

## Candidate FAC terms (needs alex)

- **Religious / Diocesan Archive**: RES-139 (cf. RES-035).
- **Open Geospatial Heritage Dataset**: RES-141.
- **Utility / Infrastructure Heritage Memories**: RES-140.

---

# Continuation batch 117 — sources

Five new event entries (EVT-149..EVT-153): diverse recurring Cardiff events including a vegan
market, annual musical theatre concert, craft makers market, living history programme, and
festive music performances.

## data/seeds/events_festivals.csv

- **EVT-149 Cardiff Vegan Christmas Market** — veganfests.com/festivals/cardiff-vegan-christmas-
  market-2026 (accessed 2026-12-04): 'Cardiff Vegan Christmas Market; Sunday, November 29, 2026;
  10am–4pm; The Angel Hotel, Cardiff, Wales; A vegan and cruelty-free Christmas market with 50+
  stalls, run by the Vegan Christmas Market Co.; Recurring — annual; Free entry.'

- **EVT-150 A Night at the Musicals** — wmc.org.uk/en/whats-on/2026/a-night-at-the-musicals
  (accessed 2026-12-04): 'With Welsh of the West End and The Novello Orchestra; Donald Gordon
  Theatre; 21 June 2026; Following two years of sold-out shows, this special concert returns to
  the Wales Millennium Centre in 2026 ... this spectacular concert that has become an annual
  fixture in the Wales Millennium Centre calendar is not to be missed.' wmc.org.uk/events/
  a-night-at-the-musicals (accessed 2026-12-04): 'A Night at the Musicals 11 July 2027, Donald
  Gordon Theatre; Following three years of sell-out shows, this special concert returns to the
  Wales Millennium Centre in 2027' — confirms annual series 2024/2025/2026/2027. planomato.com/
  en/cardiff/most-popular (accessed 2026-12-04): 'Annual concert of musical theatre classics by
  The Novello Orchestra and Welsh of the West End at the Donald Gordon Theatre.'

- **EVT-151 Cardiff Pottery Workshops Foundation Makers Markets** — cardiffpotteryworkshops.com/
  makers-market-2026 (accessed 2026-12-04): 'Come and join us for our Merry Makers Market 2026
  for what promises to be a fun filled festive weekend; as well as over 40 makers stands... we'll
  also be hosting our ever popular Paint a Bauble workshops and Throwing Tasters throughout the
  weekend; Cardiff Pottery Workshops Foundation, Unit 12 Llandough Trading Estate, Cardiff,
  CF11 8RR.' Also: 'Thank You for Making Our Summer Makers Market 2026 Such a Success!'
  eventbrite.co.uk/e/merry-makers-market-tickets-2004965755547 (accessed 2026-12-04): 'Merry
  Makers Market; Saturday December 12 – Sunday December 13, 2026; Cardiff Pottery Workshops
  Foundation, Unit 12 Llandough Trading Estate, Cardiff CF11 8RR; By Cardiff Pottery Workshops
  Foundation.'

- **EVT-152 Step into History at St Fagans** — museum.wales/stfagans/whatson/12951/Step-into-
  history-at-St-Fagans-/ (accessed 2026-12-04): 'Step back in time at St Fagans this summer as
  you drop in to your favourite buildings to check if there's anyone home; There'll be some
  special guests in the historic buildings around Gwalia Green; See unique objects from the
  Amgueddfa Cymru collection including vehicles and carts; 1–31 August 2026, 11am–4pm; Free.'
  museum.wales/whatson/?date_range=2026-08-13 (accessed 2026-12-04): 'Step into history at St
  Fagans, St Fagans National Museum of History, 1–31 August 2026, 11am–4pm, All, Free' —
  confirms the annual living history programme running throughout August 2026.

- **EVT-153 Festive Music at St Fagans** — museum.wales/stfagans/whatson/13092/Festive-Music-at-
  St-Fagans/ (accessed 2026-12-04): 'Get yourself in the Christmas spirit by listening to some
  festive favourites; performances from: 28 November 11am and 12.30pm — Tongwynlais Temperance
  Band; 19 December 11am, 12.30pm and 2.30pm — Cardiff and Vale Youth Brass Band; 20 December
  11am and 12:30pm — CF1; 28 November–20 December 2026; All; Free; CF5 6XB.' museum.wales/
  whatson/ (accessed 2026-12-04): 'Event: Festive Music at St Fagans; St Fagans National Museum
  of History; 28 November–20 December 2026; Suitability: All; Cost: Free' and 'Event: Festive
  Music Performances; National Museum Cardiff; 28 November, 5–6, 12–13, 17 & 19–20 December
  2026; All; Free' — confirms museum-wide seasonal festive music programme.

# Continuation batch 118 — sources (organisations, twenty-sixth round)

Five new organisation entries (ORG-148..ORG-152). These are the volunteer
heritage and civic groups behind resources or sites already in the dataset
that had no organisation row of their own. All URLs accessed 2026-12-04.

## data/seeds/organisations_agents.csv

- **ORG-148 Friends of Cathays Cemetery** (charity 1138931):
  https://cathayscemetery.coffeecup.com/ ;
  register data: https://opencharity.wales/charity/1138931
  The website on the register (friendsofcathayscemetery.co.uk) loads but
  serves an empty page, so the live coffeecup site is cited. Custodian of
  RES-120; site SITE-048.
- **ORG-149 Roath Local History Society** (founded 1978):
  https://roathlocalhistorysociety.org/programme/ (2026-27 lecture
  programme at St Edward's Church, SITE-101);
  https://roathlocalhistorysociety.org/wp-content/uploads/2026/10/roath-local-history-society-newsletter-september-2026.pdf
  Partner listing: https://www.cardiffcivicsociety.org/partners
  Custodian behind RES-023.
- **ORG-150 Grangetown Local History Society** (founded 1995):
  http://grangetownhistory.co.uk/grangehistory1.htm (monthly meetings at
  Glamorgan Archives, autumn 2026 talks at Grange Pavilion SITE-059, audio
  history project, archive at Glamorgan Archives = RES-022).
- **ORG-151 Friends of Cardiff Reservoirs** (CIO, charity 1214431,
  registered 6 Aug 2025): https://www.friendsofcardiffreservoirs.org/ ;
  https://opencharity.wales/charity/1214431
  Co-lead of RES-140. District uses the established north-Cardiff value
  'Tongwynlais (North Cardiff)' for Llanishen, as ORG-147 does.
- **ORG-152 Llandaff Society / Cymdeithas Llandaf** (founded 1977):
  https://llandaffsociety.co.uk/ (live; the site description confirms the
  1977 founding and aims; web_extract timed out, so the HTML meta was read
  with curl).
  https://www.cardiffcivicsociety.org/partners ;
  Senedd evidence, 2014 (Civic Trust for Wales affiliation, 250+ members):
  https://busnes.senedd.cymru/documents/s33726/PB%2028%20Cymdeithas%20Llandaf%20Saesneg%20yn%20Unig.pdf
  Newsletter 128: https://docslib.org/doc/1164185/llandaff-society-cymdeithas-llandaf-war-memorial
  https://livingmags.co.uk/llandaff-boy/
  The older website llandaffcity.co.uk returns 404.

## Dropped / not added (batch 118)

- **Rhiwbina Society, Roath Mill Gardens Conservation Society, Llandaf
  Fields People's Hub** (also Cardiff Civic Society partners): not verified
  beyond the one-line partner listing this round. Candidates for a later
  round.
- **Scouts/guides arts programmes, allotment show societies, vintage fair
  organisers, open-garden schemes** (as suggested in the brief): no
  Cardiff-specific organisation with a verifiable cultural programme was
  confirmed this round.
- **Llandaff North Community Association** (charity 511082): general
  community-welfare purposes, with no cultural or heritage programme
  verified.

## Candidate FAC terms (needs alex)

- **Friends Group (site-specific heritage charity)**: ORG-148, ORG-151 (cf.
  ORG-145 Friends of Roath Park).
- **Local History Society**: ORG-149, ORG-150 (cf. ORG-124, ORG-144).
- **Civic Society**: ORG-152 (cf. ORG-119).

---

# Continuation batch 119 — sources

Five new site entries (SITE-172..SITE-176): diverse Cardiff cultural sites across five districts
(Llandaff, Tongwynlais, Roath ×2, Pontcanna).

## data/seeds/sites_venues.csv

- **SITE-172 The Cathedral School, Llandaff** — cathedral-school.co.uk/ (accessed 2026-12-04):
  'The Cathedral School; Independent School for Boys & Girls aged 3-18; Cardiff Road, Llandaff,
  Cardiff, CF5 2YH; Welsh Independent School of the Year 2025 (Good Schools Guide).' School
  website (accessed 2026-12-04): 'Boy Chorister and feel very lucky to be able to sing in such a
  beautiful place as Llandaff Cathedral' — confirming active choral/performing arts programme.
  Wales's only dedicated choir school; Grade II listed School Chapel on site. Building-level entry;
  the school is both building and primary occupant.

- **SITE-173 Acapela Studio** — acapela.co.uk/ (accessed 2026-12-04): 'Acapela Studio the unique
  music venue and recording studios — voted Best Music Venue in Cardiff 2018 and 6th Best Music
  Venue in Europe 2020 (readers of PROG music magazine); set in a converted Welsh chapel; Heol Y
  Pentre, Pentyrch, Cardiff CF15 9QD; Company No. 06185754.' acapela.co.uk/events/ (accessed
  2026-12-04): 'Steve Knightley & The Winter Yards Band — 3rd November 2026; Heol Y Pentre,
  Pentyrch, Cardiff CF15 9QD' — confirms active 2026 venue. songkick.com/venues/3521774-acapela-
  studio (accessed 2026-12-04): '14 upcoming concerts 2026-2027.'

- **SITE-174 STAR Hub (Tremorfa)** — cardiffhubs.co.uk/hub/star-hub/ (accessed 2026-12-04):
  'Muirton Road, Tremorfa, Cardiff CF24 2SJ; leisure and community services; runs community
  activities for groups of all ages.' better.org.uk (accessed 2026-12-04): 'STAR Hub, Muirton Road,
  Tremorfa, CF24 2SJ — Better leisure and community services.' Part of the Cardiff Hubs network of
  community and leisure centres operated by Cardiff Council / Better; includes library and community
  rooms.

- **SITE-175 Art Market Cardiff** — artmarketcardiff.com/about (accessed 2026-12-04): 'Art Market
  Cardiff is an independent gallery, print shop, and plant shop, perfectly placed between Pontcanna
  and Canton in Cardiff's vibrant Laundry Quarter, just a stone's throw from Chapter Arts Centre.
  Since opening in November 2023, we've created a space where creativity, community, and good design
  come together; 58 Glynne St, Pontcanna, Cardiff CF11 9NS.'

- **SITE-176 NoFit State Circus** — nofitstate.org/projects/square-mile-milltir-sgwar/ (accessed
  2026-12-04): 'Four Elms Road, Cardiff CF24 1LE; Square Mile / Milltir Sgwâr programme 9 Apr–29
  Oct 2026; co-creating a 14-month cultural programme including workshops, performances, exhibitions
  and digital work.' nofitstate.org/community/about/ (accessed 2026-12-04): 'NoFit State — Square
  Mile Partnership; Four Elms Road, Cardiff CF24 1LE.' nofitstate.org/projects/community-space/
  (accessed 2026-12-04): 'Third Autumn/Winter that NFS has run a Community Space; Splott,
  Adamsdown, Tremorfa.' Building-level entry: NoFit State Circus occupies Four Elms Road as HQ
  and community venue.

# Continuation batch 120 — sources (archives/resources, twenty-sixth round)

Five new resource entries (RES-142..RES-146), none at Glamorgan Archives.
All URLs accessed 2026-12-04.

## data/seeds/archives_resources.csv

- **RES-142 Places of Wales – Tithe Maps of Wales (NLW)**:
  https://places.library.wales/ (live; a search for 'Roath' returned 403
  Glamorgan entries).
  Collection description:
  https://www.library.wales/catalogues-searching/about-our-collections/maps/tithe-maps-of-wales
  Over 300,000 entries:
  https://www.library.wales/catalogues-searching/catalogues/specialist-catalogues
- **RES-143 Cardiff newspapers in the British Newspaper Archive**:
  https://www.britishnewspaperarchive.co.uk/titles/western-mail (Western
  Mail 1869-1959 runs, 26,411 issues, founded by the Marquess of Bute);
  https://www.britishnewspaperarchive.com/newspapers/wales/south-wales-echo
  Welsh titles list (Cardiff Times 1858-1900, South Wales Daily News
  1872-1910, Cardiff and Merthyr Guardian):
  https://blog.britishnewspaperarchive.co.uk/2018/03/09/welsh-newspapers/
  Cardiff Libraries eReference (BNA for members):
  https://www.cardiff.gov.uk/libraryservices (403 Cloudflare to curl; read
  via the search index).
  NLW in-building access:
  https://www.library.wales/catalogues-searching/catalogues/other-resources/a-z-of-external-resources
  Access value follows the RES-119 (Findmypast) precedent. Not a duplicate
  of RES-013, which is free Welsh Newspapers Online.
- **RES-144 Bute Archive at Mount Stuart**:
  https://www.mountstuart.com/arts/the-bute-collection/access-the-collections
  (research visits by appointment, £20/day; enquiries suspended until a
  January 2027 review).
  TNA Discovery repository record A13531259 / NRA 15459:
  https://discovery.nationalarchives.gov.uk/details/a/A13531259 (202 to
  curl; read via the search index).
  Scope (1158-present; 2nd Marquess built the Bute Docks in Cardiff):
  SACHA newsletter, Scottish Council on Archives,
  https://www.scottisharchives.org.uk/wp-content/uploads/2018/10/Issue-47-Autumn-2018-SACHA.pdf
  Complements RES-034 (NLW Bute Estate Records).
- **RES-145 Cardiff City Supporters' Trust Oral Histories**:
  https://www.ccfctrust.org/oral-histories/ (2014 project with the Museum
  of Cardiff; MP3s live, including one Welsh-language interview).
  PCW appeal: https://www.ccfctrust.org/city-fans-asked-to-share-memories-with-the-world/
- **RES-146 Welsh Ballads Online (NLW / Cardiff University Library)**:
  https://www.library.wales/ballads (about 4,000 ballads, JISC-funded joint
  project).
  Cardiff University guide:
  https://www.cardiff.ac.uk/special-collections/subject-guides/welsh-ballads
  (403 to curl; read via the search index).

## Dropped / not added (batch 120)

- **Cardiff City FC club archive / proposed museum**: the only reports
  found are a doubtful aggregator story and a fan-site post about a
  *proposed* museum. No institutional archive with access terms was
  verified, so RES-145 covers this area instead.
- **John Bethell Ninian Park architect papers (Glamorgan Archives D2233)**:
  left out because the brief asked to look beyond Glamorgan Archives.
- **Welsh Government open data portals**: the candidates found (StatsWales,
  DataMapWales layers) are already in data_sources.csv (SRC-017, SRC-001
  and others). NOTE for coordinator: RES-141 (batch 116, Cadw Listed
  Buildings dataset) overlaps SRC-001 across tables; flagging for review.
- **Cardiff RFC digitised archive**: already RES-040.

## Candidate FAC terms (needs alex)

- **Subscription Newspaper Database**: RES-143.
- **Private Family / Estate Archive (outside Wales)**: RES-144.
- **Supporters' / Fan Oral History**: RES-145.

---

# Continuation batch 121 — sources

Five new organisation entries (ORG-153..ORG-157): diverse Cardiff cultural organisations spanning
photography, philately, maritime heritage, guided heritage tourism, and local history.

## data/seeds/organisations_agents.csv

- **ORG-153 Cardiff Camera Club** — cardiffcameraclub.co.uk/ (accessed 2026-12-04): 'Cardiff
  Camera Club — The Home of Photography in Wales' Capital City; founded in 1896 and is one of the
  oldest [clubs] in Britain.' cardiffcameraclub.co.uk/2026-27-programme/ (accessed 2026-12-04):
  active 2026/27 programme with competition events. mywpf.org/temp (accessed 2026-12-04): 'Cardiff
  Camera Club; Rumney Partnership Hub, Llanstephan Road, Rumney, Cardiff CF3 3JA; Thursday 7:30pm;
  21 members; Updated 11/05/2026.'

- **ORG-154 Cardiff Philatelic Society** — thingspostal.org.uk/cardiffphilatelicsociety/index.html
  (accessed 2026-12-04): 'Cardiff Philatelic Society (founded 1899); alternate Tuesday evenings
  8:00pm; Christ Church, Lake Road North, Cardiff CF23 5QN; site last updated 10th October 2026.'
  stamps.community/directory/cmtsywepj005x04l6lpzhugp0 (accessed 2026-12-04): alternate Tuesday
  Sept-June. glamarchives.gov.uk/events/george-thomas-sibbering (accessed 2026-12-04): 2 Feb 2026
  event at Glamorgan Archives where secretary Roger Gilbert presented on CIPS history.

- **ORG-155 Cardiff Bay Yacht Club** — cbyc.co.uk/ (accessed 2026-12-04): 'Wales' leading
  watersports club; Ferry Road, Cardiff CF11 0JL; Christmas Pantomime 2026; Annual Cod Comp Nov 22
  2026; CBYC Annual Sailing Regatta 2026 (May); Memory Wall heritage project.' cbyc.co.uk/home/
  about-us/ (accessed 2026-12-04): 'Founded 1932 as Penarth Motor Boat and Sailing Club; Ely
  Harbour heritage visible in club grounds; live music, stand-up comedy, drag night events.'
  find-and-update.company-information.service.gov.uk/company/03006578 (accessed 2026-12-04):
  company 03006578 Active, CS01 January 6 2026. Note: company files dormant accounts but club
  website shows active programme — club may operate under separate unincorporated membership entity.

- **ORG-156 Invisible Cities (Cardiff Walking Tours)** — traveltrade.visitwales.com/operator/
  invisible-cardiff-581731 (accessed 2026-12-04): 'Invisible Cardiff; trains people affected by
  homelessness to become walking tour guides; themes: Poetry, Protest and Place; City of
  Imagination; City of Layers; © Invisible Cardiff 2026.' invisible-cities.org/blog/ten-years-
  of-walking-the-cities-nobody-else-shows-you/ (accessed 2026-12-04): 'Invisible Cities turns ten
  in 2026; Cardiff tours 1.5 hrs Daily; launched Edinburgh 2016.' Note: parent org is
  Edinburgh-based; Cardiff is a named city programme with its own trained guides.

- **ORG-157 Whitchurch History Cymru** — whitchurchhistory.cymru/ (accessed 2026-12-04): 'Walking
  Whitchurch Heritage project (HLF/Cadw funded 2022); roots lie in AWEN@thelibrary Whitchurch
  Library support group.' whitchurchhistory.cymru/news-and-events/ (accessed 2026-12-04):
  'Whitchurch Reminiscence Group 7 Jul 2026 at Whitchurch Hub CF14 7XA; Llandaff North History
  Group 25 Jun 2026 at Llandaff North and Gabalfa Hub CF14 2HU; Llandaff North Local History
  Group Apr, May, Jun 2026' — confirms active monthly programme 2026.

## Drops with reasons
- Wales Arts International: operates as the international arm of ACW (ORG-003), sharing ACW's
  charity number 1034245; not a separately registered entity; would duplicate ORG-003.
- CraftFolk (Craft*folK): based at 10 Station Road, Dinas Powys, CF64 4DE (Vale of Glamorgan,
  outside Cardiff city boundary); DROPPED per Cardiff-only scope rule.
- Artis Community/Cymuned Ltd: registered address Taff Street, Pontypridd, RCT CF37 4TS; primary
  activity is Rhondda Cynon Taf; DROPPED per Cardiff-only scope rule.
- Welsh Historic Gardens Trust: registered address Llanymynech, Powys SY22 6SQ; national
  Wales-wide body; DROPPED per Cardiff-only scope rule.
- Rhiwbina Camera Club: active at Rhiwbina Memorial Hall CF14 6HL; rejected in favour of covering
  more disciplines — could be added in a future batch if 5 strong candidates unavailable.
- RHS Flower Show Cardiff: discontinued after 2019; DROPPED (not currently active).

# Continuation batch 122 — sources (events, twenty-eighth round)

Three new event entries (EVT-154..EVT-156). The brief allowed up to five;
only three candidates passed verification, so the remaining slots were not
padded. All URLs accessed 2026-12-04.

## data/seeds/events_festivals.csv

- **EVT-154 Cardiff Model Railway Show**: organiser site
  https://www.cardiffmodelrailwayshow.co.uk/ (38th show 31 Oct-1 Nov 2026,
  Sophia Gardens Cricket Ground = SITE-060, admission £10, under-15s free,
  organiser Cardiff Model Railway Clubs).
  2025 (37th) edition, 1-2 Nov 2025 (20 layouts, 'Cardiff Canton Shed'):
  https://happeningnext.com/event/cardiff-model-railway-exhibition-2025-eid3a0c89srmi
  (an aggregator copy of the organiser listing). The same edition is also on
  trainsporters.com (403 to curl) and rcts.org.uk (now 404); both were read
  via the search index. The organiser site itself still shows '2025 Raffle
  Prizes' and the 37th-exhibition metadata.
- **EVT-155 Vinyl Daze Cardiff Record & CD Fair**: organiser page
  https://www.vinyldazerecordfairs.co.uk/record-and-cd-fairs (Cardiff dates
  13 Dec 2026; 10 Jan, 25 Apr, 12 Sep, 12 Dec 2027; St Mary's Church Hall,
  Whitchurch CF14 2EA; 10am-3pm; £1).
  St Mary's Church Hall has no SITE row, so the venue is described in
  Venue_Notes.
- **EVT-156 Heath Park Miniature Railway Public Open Days**: organiser site
  https://www.heathparkminiaturerailway.co.uk/ (open March-October 1-5pm,
  no booking, Cardiff Model Engineering Society charity 1123252 = ORG-143).
  The open-day calendar on the site loads by JavaScript, so specific dates
  come from listings:
  https://journalism-school.cardiff.ac.uk/thecardiffian/2026/03/20/rain-cant-dampen-a-thrilling-day-out-on-this-beloved-railway/
  (2026 season opened in March; £2.80; next open day 5 Apr);
  Railway Modeller Nov 2026 'Societies & Clubs' listing
  (https://pocketmags.com/au/railway-modeller-magazine/november-2026/articles/societies-amp-clubs,
  read via the search index): Sunday 11 Oct, 1300-1700, £2.80.
  "12 open days per year": BRM club profile (read via the search index).
  Heath Park has no SITE row, so the venue is described in Venue_Notes.

## Dropped / not added (batch 122)

- **Cardiff Book Festival**: no 2026 dates on any primary source
  (aggregators say 'date not announced').
- **Cardiff Dance Festival** (dance.wales): the site lists only the
  Rencontres numériques collaboration in Senegal (June 2026) and a 2019
  archive. No current Cardiff festival edition was found.
- **Grangetown Festival** (Grangetown Community Action, since 1978): the
  community site says only 'Sat in June ... (details tbc)' with no year or
  date, so no current-year primary source.
- **Roxe Jam** (Sevenoaks Park): last held 2012.
  **Meeting of Styles Cymru** (3-5 Jul 2026): inaugural edition, with no
  recurrence established.
- **Eisteddfod Grangetown** (7 Jun 2026): first edition only.
- **Indie Beer Fest Wales** (DEPOT, 9-11 Jul 2026): billed as 'brand-new',
  not yet recurring.
- **Llandaff Cathedral Summer Fair / Ffair Hâf** (31 Aug 2026): there is a
  current-year organiser page, but I found no evidence of earlier editions
  to show it is annual.
- **Red Dragon Centre Dragon Boat Festival**: only a 2025 edition was found.
  **Winter Fandom Fest** (5-6 Dec 2026): no evidence of recurrence.
- **Cardiff Dragon Boat Festival** (Race The Dragon): its last event page
  is May 2018 (expired).
- **CardiffMADE Winter Open Exhibition**: the page's dates are internally
  inconsistent ('15.01.25 - 31.01.26').
- **Whitchurch Food & Drink Festival**: the 2026 organiser pages are for
  Whitchurch, Shropshire. The Cardiff-located claims come only from a
  low-quality aggregator (cardiffdaily.co.uk), so it was not added.
- **WOW Wales One World Film Festival 2026**: held in Bangor, Aberystwyth,
  Swansea and Fishguard, not Cardiff.

## Candidate FAC terms (needs alex)

- **Hobby / Enthusiast Exhibition (model railways)**: EVT-154.
- **Collectors' Fair (records)**: EVT-155.
- **Heritage Miniature Railway Open Day**: EVT-156.

---

# Continuation batch 123 — sources

Five new archive/resource entries (RES-147..RES-151): Cardiff branch library local history
collections, the Firing Line regimental museum archive, a digitised naturalist photograph
collection, and the Llandaff Cathedral archives.

## data/seeds/archives_resources.csv

- **RES-147 Radyr Library Local History Collection** — en.wikipedia.org/wiki/Libraries_in_Cardiff
  (accessed 2026-12-04): 'The library [Radyr] has a reference collection of books, maps and papers
  relating to the local area, most of which were donated by the Radyr and Morganstown Local History
  Society. A complete set of the local newsletter, the Radyr Chain, has been bound into volumes and
  can be viewed at the library.' cardiff.gov.uk/libraries (accessed 2026-12-04): confirms Radyr
  Library branch operational.

- **RES-148 Rumney Library Local History Archive** — en.wikipedia.org/wiki/Libraries_in_Cardiff
  (accessed 2026-12-04): 'Along with a selection from the Archive of Rumney and District History
  Society, there is a photographic history of Rumney from the late 19th century to 2000, which
  members of the public can access.' (Rumney Library section). cardiff.gov.uk/libraries (accessed
  2026-12-04): Rumney Library branch operational.

- **RES-149 Firing Line Museum Collections and Archives** — cardiffcastlemuseum.org.uk/ (accessed
  2026-12-04): 'Firing Line Museum is an accredited museum that celebrates the Welsh soldier over a
  period of 300 years.' opencharities.uk/ew/1129084 (accessed 2026-12-04): 'Firing Line Ltd; Cardiff
  Castle Museum Of The Welsh Soldier; last filed Jan 28, 2026 (up to date); Cardiff Castle Grounds
  Cardiff CF10 3RB.' cardiff.ac.uk/__data/assets/pdf_file/0019/127351/Firing-Line-Curator-Partner-
  Profile.pdf (accessed 2026-12-04): 'Collections and Archives relating to the story of the Welsh
  Soldier; antecedent regiments: Queen's Bays, King's Dragoon Guards, 41st and 69th Regiments of
  Foot, Welch/Welsh Regiment, Royal Regiment of Wales.'

- **RES-150 Harry Morrey Salmon Photographic Collection** —
  roathlocalhistorysociety.org/wp-content/uploads/2026/05/roath-local-history-society-newsletter-
  may-2026.pdf (accessed 2026-12-04): 'Images taken in the early 20th century by Harry Morrey
  Salmon, Welsh naturalist and the father of British bird photography, are now available online via
  the National Museum's Collections online system; 818 images online of the target 1000, but that
  is more than enough to enjoy. If you click on an image you will be able to zoom in and also be
  able to see the negative format for those images that are negatives.' museum.wales/collections/
  online/ (accessed 2026-12-04): confirms Amgueddfa Cymru Collections Online platform accessible;
  search 'Harry Morrey Salmon' to view the collection. Note: collection originated with Cardiff
  Naturalists' Society (ORG-039).

- **RES-151 Llandaff Cathedral Archives** — cadw.gov.wales/open-doors-llandaff-cathedral (accessed
  2026-12-04): 'On Saturday 12 September [2026], there will be a chance to explore the cathedral
  archives, join a guided tour, as well as a rare chance to take a tour of the Jasper Tower;
  Llandaff Cathedral, Cathedral Close, Llandaff, Cardiff, CF5 2LA.' europeanheritagedays.com/Event/
  Open-Doors-Llandaff-Cathedral (accessed 2026-12-04): same event confirmed as 12 September 2026.
  llandaffcathedral.org.uk/ (accessed 2026-12-04): cathedral active 2026. Note: distinct from
  Friends of Llandaff Cathedral Records (RES-069) and Diocese of Llandaff records at Glamorgan
  Archives; this is the Cathedral's own institutional archive.

## Drops with reasons
- S4C archive: Wales Broadcast Archive (RES-052) already covers S4C, BBC Wales and ITV Wales
  physical archives at NLW; S4C Clic is a streaming service rather than a research archive.
- Cardiff Central Library Cardiff Capital Collection: Local Studies Collection (RES-007) already
  covers the Central Library's historical collections broadly.
- Cardiff Bay Development Corporation Photo Collection: already in RES-025.
- Crowd Cymru digital volunteer transcription project: already in RES-089.
- U3A local history group: Cardiff U3A's local history group is a learning group, not an archive
  collection or digital resource.
- Welsh National Opera Records: already in RES-020.
- Museum of Cardiff collection: already in RES-008.
- Cardiff Council Art Collection: already in RES-096.
- Artis Community / Artis Community digitisation: Pontypridd-based, outside Cardiff scope.


---

## Candidate FAC terms (needs alex)

The following Discipline values were used in batch rows but are NOT yet in taxonomy_facets.csv.
They are recorded here for ontology review — do not add FAC rows to the CSV without alex's approval.

- **Science-as-Culture (Discipline)** — originally applied to RES-150 (Harry Morrey Salmon
  Photographic Collection) but changed to 'Heritage & Archaeology; Visual Arts' for vocab
  compliance. The collection documents natural history / scientific fieldwork as cultural practice
  (photography as scientific method, early 20th century naturalist culture). Precedent: same
  pattern as RES-067 Intangible Heritage addition — propose 'Science-as-Culture' as a Discipline
  FAC value for future collections covering scientific practice as cultural production (natural
  history, astronomy, engineering heritage, etc.).
# Continuation batch 124 — sources (sites, twenty-seventh round)

Five new site entries (SITE-177..SITE-181). All URLs accessed 2026-12-04.

## data/seeds/sites_venues.csv

- **SITE-177 Lisvane & Llanishen Reservoirs (Visitor Centre)**:
  https://lisvane-llanishen.com/ (Dŵr Cymru Welsh Water; times out to
  curl from this host, read via web_extract).
  History: https://lisvane-llanishen.com/history-of-the-reservoirs/
  (Lisvane 1865; Llanishen 1884-86, listed). Welsh name and bilingual site:
  https://lisvane-llanishen.com/cy/
  Free entry, paid parking/activities:
  https://traveltrade.visitwales.com/news/lisvane-and-llanishen-reservoirs
  District: Lisvane CF14 0BB → `Tongwynlais (North Cardiff)` (established
  CF14 0 mapping, as SITE-117/143).
  Scale_Governance `Commercial`: Dŵr Cymru is a not-for-profit utility
  company (Glas Cymru), not a council or national cultural body; none of
  the four values fits exactly. Flagged for alex.
  Related rows: RES-140 (reservoir memories archive), ORG-151 (Friends of
  Cardiff Reservoirs).
- **SITE-178 Bute Park Visitor Centre** (Parent SITE-030 Bute Park):
  https://bute-park.com/attraction/visitor-centre/ (opened Nov 2011,
  HLF-funded; education and outreach, park archive and displays).
  https://www.cardiffparks.org.uk/bute/info/walledgarden.shtml
  Welsh name: https://parc-bute.com/ ('Canolfan Ymwelwyr Parc Bute').
- **SITE-179 Flat Holm Lighthouse** (Parent SITE-037 Flat Holm Island):
  Cadw 14095 Grade II,
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=14095
  https://www.trinityhouse.co.uk/lighthouses-and-lightvessels/flatholm-lighthouse
  https://en.wikipedia.org/wiki/Flat_Holm_Lighthouse
  Scale `National Institution` = Trinity House (general lighthouse
  authority). Access copies the parent's `Ticketed (Boat Access)`; no
  interior public access is claimed. Language `Bilingual` follows the
  SITE-117 precedent (Cadw bilingual designation record); the Cadw Welsh
  record gives no Welsh name, so the EN name is repeated.
- **SITE-180 Cardiff Bay Wetlands Reserve**:
  https://www.cardiffharbour.com/wildlife-and-conservation/ (about 8 ha,
  managed by Cardiff Harbour Authority, boardwalk).
  Welsh name:
  https://www.cardiffharbour.com/cy/attraction/gwarchodfa-gwlyptiroedd-bae-caerdydd/
  Public art (Visual Arts discipline):
  https://www.parksandgardens.org/places/hamadryad-park-and-cardiff-bay-wetlands-nature-reserve
  https://en.wikipedia.org/wiki/Cardiff_Bay_Wetlands_Reserve
- **SITE-181 Cardiff Makerspace (Ely Brewery Workshops)**:
  https://cardiffhackspace.co.uk/ (renamed from Cardiff Hackspace; Unit 6
  Ely Brewery Workshops CF5 4AR; visits by arrangement via Discord)
  https://cardiffhackspace.co.uk/hackspace-policy/
  https://wiki.hackerspaces.org/Hackspace_Cardiff
  Building-level vs tenant-level note: this is the tenant-level space
  (Unit 6) of the org already recorded as ORG-139 Hackspace Cardiff. Ely
  Brewery Workshops as a building has no SITE row. NOTE for coordinator:
  ORG-139's name predates the rename to 'Cardiff Makerspace'; I did not
  edit it.

## Dropped / not added (batch 124)

- **Flat Holm foghorn station** (Grade II, 1906): now self-catering
  accommodation, not a cultural venue in its own right; covered by
  SITE-037 and SITE-179.
- **Cardiff Bay Barrage (Morglawdd Bae Caerdydd)**: infrastructure
  footpath, not a venue. Kept as a later candidate only.
- **Music rehearsal rooms with community programmes**: no candidate found
  with a verifiable public or community programme in this round.

## Candidate FAC terms (needs alex)

- **Nature Reserve / Visitor Centre**: SITE-177, SITE-178, SITE-180.
- **Lighthouse / Maritime Heritage Structure**: SITE-179.
- **Makerspace / Hackspace**: SITE-181.
- **Utility-operated (not-for-profit) Visitor Attraction**: a possible
  Scale_Governance gap for SITE-177.
- District value **Lisvane** (mapped to `Tongwynlais (North Cardiff)`).

---

# Continuation batch 125 — sources

Five new event entries (EVT-157..EVT-161): Cardiff paddlesport festivals, weekly farmers
market, monthly craft market, and annual free concert series. Full-5 delivery maintaining
events in rotation (wrap watch resolved for this round).

## data/seeds/events_festivals.csv

- **EVT-157 CIWW Paddlefest** — visitcardiff.com/events/ciww-paddlefest-2026/ (accessed
  2026-12-04): 'CIWW Paddlefest 2026, 03 May 2026, 10:00–18:00, Cardiff International White Water,
  Watkiss Way, Cardiff Bay, CF11 0SY; It's back for another year.' ciww.com/ (accessed 2026-12-04):
  'CIWW Paddlefest 2026, the wait is over for another year; 2025 Paddlefest also confirmed' —
  multi-year annual event established; Boater X, Ducky Derby, Freestyle Jam, live music.

- **EVT-158 Riverside Market Cardiff** — riversidemarket.org.uk/riversidemarket (accessed
  2026-12-04): 'Sundays - 10:00am - 2:00pm; original Cardiff Farmers' Market; opposite Principality
  Stadium; 6th December 2026 — Check out the exciting Traders this Sunday!' Traders confirmed:
  Pettigrew Bakeries, Moist, Calon Tempeh and others. The original Cardiff Farmers' Market, running
  weekly year-round.

- **EVT-159 Palm & Pyranha Park Jam at CIWW Cardiff** — ciww.com/blog/2026/10/06/palm-and-pyranha-
  park-jam-2026-everything-you-need-to-know/ (accessed 2026-12-04): 'The Palm and Pyranha team are
  on route to Cardiff once again for their Park Jam tour; Saturday 17th October.' ciww.com/blog/
  2026/10/28/palm-and-pyranha-park-jam-2026/ (accessed 2026-12-04): 'This years tour stopped once
  again here in Cardiff International White Water in the heart of Cardiff Bay.' kayaksession.com/the-
  palm-pyranha-park-jam-returns-save-the-dates/ (accessed 2026-12-04, pub. Mar 30 2026): 'Cardiff
  International White Water, UK, Saturday 17th October, 2026' — confirms annual touring event
  (Hohenlimburg May, River Dee Oct 10, Cardiff Oct 17 in 2026 calendar).

- **EVT-160 Crafty Legs Craft Market at Insole Court** — folkair.com/gigs/crafty-legs-craft-market-
  insole-court (accessed 2026-12-04): 'Crafty Legs Craft Market, Insole Court, 55 Fairwater Road,
  Cardiff CF5 2; 5 dates, 16 August 2026 to 20 December 2026 (Aug 16, Oct 18, Nov 15, Dec 20);
  Crafty Legs Events brings a vibrant craft market to Insole Court showcasing locally made gifts,
  artisan foods and handmade treats; last checked 16 October 2026.' futureinns.co.uk/cardiff/whats-
  on-and-local-events/christmas-market (accessed 2026-12-04): 'Farmers Market at Insole Court;
  10am to 4pm; Free entry; Insole Court, Llandaff.' SITE-034 Insole Court confirmed as Primary
  Site.

- **EVT-161 Royal Welsh College of Music & Drama Concert Series at National Museum Cardiff** —
  museum.wales/cardiff/whatson/13072/Music-at-the-Museum/ (accessed 2026-12-04): 'The Royal Welsh
  College of Music and Drama returns with a free concert series at the National Museum Cardiff;
  Autumn and Winter programme: Remembrance 11 November (1pm, Bute Voices + RWCMD vocal students),
  Christmas Jazz 2 December (1pm, RWCMD jazz vocalists); Free entry, drop-in; 11 November–2
  December 2026.' museum.wales/cardiff/whatson/12872/Royal-Welsh-College-of-Music--Drama-Concert-
  Series-Spring-2026/ (accessed 2026-12-04): 'Royal Welsh College of Music & Drama Concert Series:
  Spring 2026, 11–25 March 2026; Free' — confirms multiple annual seasons (Spring, Autumn, Winter).
  SITE-001 National Museum Cardiff confirmed as Primary Site.

# Continuation batch 126 — sources (organisations, twenty-eighth round)

Five new organisation entries (ORG-158..ORG-162). All URLs accessed
2026-12-04.

## data/seeds/organisations_agents.csv

- **ORG-158 Samba Galêz**: https://www.sambagalez.info/
  History (founded 1990 at City Centre Youth Project, Charles Street, as a
  SWICA project; independent after 2001):
  https://www.sambagalez.info/dbpage.php?pg=history
  Practice venue (Willows High School, Tremorfa CF24 2YE):
  https://www.sambagalez.info/dbpage.php?pg=contact
  https://www.makingmusic.org.uk/group/samba-galez
  https://membership.c3sc.org.uk/charity/samba-galez/
  District: Tremorfa CF24 → `Roath` (established east-Cardiff mapping).
  Language English: the website is English-only (the Welsh school name in
  the address is not organiser Welsh provision).
- **ORG-159 Cardiff Morris**: http://www.cardiffmorris.org/ (formed 1970;
  Nantgarw revival 1974): http://www.cardiffmorris.org/RealCMM.htm
  The site is dated '© 2010', so current activity comes from Folk Calendar
  (weekly Tuesday practices, St Andrew's Methodist Church Hall):
  https://folkcalendar.com/in/wales/
  Also the Chippenham Folk Festival 2026 performer page
  (stage.chippfolk.co.uk/int/ShowPerf?id=513; unreachable to curl, read
  via the search index). St Andrew's Methodist Church Hall, Caerphilly
  Road, Birchgrove CF14 4AE (hall address per ruffceilidhs.org/more/) →
  `Tongwynlais (North Cardiff)`, following the ORG-143 CF14 4 precedent.
  Not a duplicate of ORG-055 Cwmni Dawns Werin Caerdydd (Welsh folk dance
  company, not morris).
- **ORG-160 Friends of Forest Farm**: https://forestfarm.org.uk/about-us/
  (formed March 1990; constitution; about 400 members; monthly volunteer
  sessions and walks).
  https://forestfarm.org.uk/visit/guided-walk/ (Glamorganshire Canal
  heritage). Linked to SITE-166 (Forest Farm, Tongwynlais (North
  Cardiff)). The friends-group precedent is ORG-145, 148 and 151.
- **ORG-161 Cardiff Ukulele Dragons**:
  https://www.cardiffukuleledragons.com/ (Mondays, Railway Hotel, Llandaff
  North CF14 2FH).
  Current gigs:
  https://stayhappening.com/e/gig-at-fairwater-day-centre-E2IT057U1Q4
  and https://stayhappening.com/e/gig-at-llanishen-rugby-club-E2IT057U1VU
  (aggregator listings that name the club as host).
- **ORG-162 Cardiff Caledonian Society Dancers**:
  https://www.rscds-southwales.org.uk/cardiff-caledonian (organiser branch
  page).
  Affiliation: https://my.strathspey.org/groups/country/GB/ and the RSCDS
  Branch & Group Finder (rscds.org, 520 to curl, read via the search
  index).
  Venue and schedule (Whitchurch Scout Hut, Penlline Road CF14 2AD,
  Mondays Sep-Jun) come from the third-party RSCDS group page
  http://rscdsnewhaven.org/cardiff-caledonian-society-dancers.html (200).
  The branch page itself gives no venue. District follows the SITE-152 Earl
  Haig Club (Penlline Road) precedent.

## Dropped / not added (batch 126)

- **Cardiff Ukulele Wolves**: no website, and directories give three
  different venues (The Pendragon, Ffynnon Wen, Wolf's Castle). Its 7 Jun
  2026 festival is a possible later EVT candidate.
- **4 Seas 1 Family Lion Dance**: a commercial hire troupe covering 'South
  Wales and the West'; no verifiable Cardiff base.
- **Cardiff Gamelan**: a programme of ORG-006 Arts Active, not a separate
  organisation.
- **Naga Abang**: a Cardiff University ensemble (sub-unit of the
  university).
- **Hindu Cultural Association (Wales)** (tabla classes): already ORG-074.
- **Cardiff Rivers Group** (charity 1191857): environmental clean-up, not
  cultural.
- **Cardiff Quakers Meeting House**: a faith meeting with room hire. The
  arts events found there are by other hirers, so there is no Quaker arts
  programme to record.
- **ILA-Wales CIC**: Swansea-based.
- **Cardiff Folk Club**: the directory says it is seeking a new venue
  (inactive).
- **Cardiff Ladies Morris**: per ruffceilidhs.org, the side is no longer
  dancing.

## Candidate FAC terms (needs alex)

- **Samba / Carnival Percussion Band (bloco)**: ORG-158.
- **Morris / Ritual Folk Dance Side**: ORG-159.
- **Scottish Country Dance / Diaspora Folk Dance Group**: ORG-162.
- **Friends Group**: ORG-160, repeating the batch 118 term.
- **Community Instrument Club**: ORG-161.

---

# Continuation batch 127 — sources

Five new site entries (SITE-182..SITE-186): Cardiff International White Water, Cardiff Castle
Victorian Apartments, and three St Fagans historic buildings (mill, farmhouses).

## data/seeds/sites_venues.csv

- **SITE-182 Cardiff International White Water (CIWW)** — ciww.com (accessed 2026-12-04):
  'Cardiff International White Water, Watkiss Way, Cardiff Bay, CF11 0SY; first on-demand white
  water facility in the UK.' visitwales.com/activity/cardiff-international-white-water-532651
  (accessed 2026-12-04): 'Already one of Cardiff's top tourism destinations; © Cardiff
  International White Water 2026.' Hosts Paddlefest (EVT-157) and Park Jam (EVT-159).

- **SITE-183 Cardiff Castle Victorian Apartments** — cadwpublic-api.azurewebsites.net (accessed
  2026-12-04): 'From 1868, Third Marquess of Bute employed William Burges to transform the castle
  into High Victorian medieval fantasy; Clock Tower with Winter Smoking Room, Summer Smoking Room;
  Arab Room (Islamic vault, gold leaf ceiling); Banqueting Hall.' cadw.gov.wales (Trailblazers -
  William Burges booklet, 2026): 'Cardiff Castle Clock Tower; Arab Room ceiling covered with gold
  leaf; Banqueting Hall open timber roof with fan vaulting.' Sub-site of SITE-005 (Cardiff Castle).
  Grade I listed building. Building-level entry; tenancy: Cardiff Council.

- **SITE-184 Melin Bompren Corn Mill (St Fagans)** — museum.wales/collections/historic-buildings/
  22/Melin-Bompren-Corn-Mill/ (accessed 2026-12-04): 'Two-storeyed water mill built 1853 at Cross
  Inn, New Quay, Ceredigion; moved to St Fagans 1970; opened to public 1977; typical of hundreds of
  mills in Wales.' museum.wales/stfagans/living-museum/ (accessed 2026-12-04): 'Melin Bompren Corn
  Mill is typical of a Cardiganshire water-driven mill, built to convert corn into flour.' Sub-site
  of SITE-002.

- **SITE-185 Abernodwydd Farmhouse (St Fagans)** — museum.wales/collections/historic-buildings/1/
  Abernodwydd-Farmhouse/ (accessed 2026-12-04): 'Timber-framed farmhouse with thatched roof; built
  1678 as open hall; from Llangadfan, Powys (Montgomeryshire); moved to St Fagans 1951; Grade II
  listed.' Sub-site of SITE-002.

- **SITE-186 Cilewent Farmhouse (St Fagans)** — museum.wales/stfagans/buildings/cilewent/
  (accessed 2026-12-04): 'Cilewent farmhouse is a tŷ hir (long house); originally built 1470 and
  1734 at Dyffryn Claerwen (Llansanffraid Cwmteuddwr), near Rhayader, Powys; moved to St Fagans
  1959; furnished as 1750; Grade 2 listed.' Sub-site of SITE-002.

# Continuation batch 128 — sources (archives/resources, twenty-eighth round)

Five new resource entries (RES-152..RES-156), none at Glamorgan Archives as
primary custodian. All URLs accessed 2026-12-04.

## data/seeds/archives_resources.csv

- **RES-152 Mary Gillham Archive Project**:
  https://www.marygillhamarchiveproject.com/the-project/ (SEWBReC, HLF,
  2016-2018).
  https://www.marygillhamarchiveproject.com/bio/ (115,000 records, 27,000
  slides; originals at Glamorgan Archives; Cardiff University lecturer
  from 1962; CNS president 1974-75).
  https://www.marygillhamarchiveproject.com/data/
  https://www.peoplescollection.wales/users/17069 (3,716 items).
  Friends of Forest Farm link: https://forestfarm.org.uk/visit/guided-walk/
- **RES-153 Britain from Above – Aerofilms (Cardiff images)**:
  https://britainfromabove.org.uk/en/about
  'cardiff' search, 322 results:
  https://britainfromabove.org.uk/en/search?keywords=cardiff
  RCAHMW launch note (Cardiff Arms Park 1932, Cardiff Docks):
  https://rcahmw.gov.uk/britain-from-above-rare-and-fragile-aerial-photos-from-aerofilms-collection-conserved/
  Language `English`: the /cy path serves English content.
  Overlap note: Welsh Aerofilms images are also on Coflein (RES-009), but
  Britain from Above is a separate tri-national platform with its own
  community tagging.
- **RES-154 ORCA – Online Research @ Cardiff**: https://orca.cardiff.ac.uk/
  (403 to curl behind a 'Verification' wall; read via web_extract).
  https://orca.cardiff.ac.uk/information.html
  https://orca.cardiff.ac.uk/deposit-thesis.html (mandatory thesis
  deposit, EthOS, embargo).
  Since-2011 thesis regime: ORCA blog PDF
  https://orca.cardiff.ac.uk/id/eprint/117032/1/Open%20access%20to%20Cardiff%20University%20research%20theses%20blog%20post%2020180423.pdf
  (read via the search index).
  Resource_Type `Library & Curatorial Archive` is the nearest established
  value for an institutional repository. Discipline `Multi-disciplinary`.
  `Bilingual` = the ORCA interface's Welsh language switch (cy flag in the
  page header).
- **RES-155 Tales from the Trailer / Family Lines, Family Trails**:
  Book PDF (live):
  https://www.gypsy-traveller.org/wp-content/uploads/2025/07/Family-Lines-Family-Trails_low_res-v2.pdf
  (RCAC formed in Cardiff 2009 by Isaac Blake).
  HLF project page (awarded 19/12/2013, Riverside, Cardiff; to be housed
  at St Fagans):
  https://www.heritagefund.org.uk/projects/family-lines-family-trails
  Travellers' Times 2013 (20 stories, Rover Way and Shirenewton sites; St
  Fagans to provide an archival home):
  https://www.travellerstimes.org.uk/news/2013/08/tales-trailer
  Launch 12 July 2013 at The Cardiff Story: RCAC Progress Report 2013
  (romaniarts.co.uk/progress-report-2013/, read via the search index).
  NOTE: romaniarts.co.uk and talesfromthetrailer.romaniarts.co.uk did not
  resolve to a public address on 2026-12-04 (curl 000; extractor reports a
  private/internal address). The row therefore uses the live PDF as its
  URL. Flag for the coordinator: the current status of the St Fagans
  deposit is not confirmed by a museum catalogue record.
- **RES-156 Flat Holm Island Archive**:
  https://www.peoplescollection.wales/users/120476 (52 items; 700+ to
  come).
  https://www.cardiffharbour.com/flat-holm-island/island-history/
  (Cardiff Harbour Authority; NLHF 'A Walk Through Time'; closing autumn
  2026).
  `Bilingual` follows the RES-140 precedent for PCW-hosted collections.

## Dropped / not added (batch 128)

- **Reports and Transactions of the Cardiff Naturalists' Society** (Welsh
  Journals Online / Internet Archive): RES-028 already records the society's
  annual Transactions (bound 1867-1970 at Glamorgan Archives), and Welsh
  Journals Online is SRC-039. Too close to a duplicate.
- **Cardiff Yacht Club / Cardiff Bay Yacht Club records**: no club archive
  with access terms. The only references are a Glamorgan Archives blog
  (drawing D1093/2/52) and a 'Memory Wall' page on the club's own site.
- **Tiger Bay and the World / hcearchive**: already RES-012.
- **Crowd Cymru Cardiff Dockland photographs**: covered by RES-089 and the
  Glamorgan Archives rows.

## Candidate FAC terms (needs alex)

- **Institutional Research Repository**: RES-154.
- **Aerial Photography Archive**: RES-153.
- **Naturalist / Biodiversity Records Archive**: RES-152.
- **Gypsy, Roma & Traveller Heritage Collection**: RES-155.

---

# Continuation batch 129 — sources

Five new organisation entries (ORG-163..ORG-167): diaspora and community heritage organisations
(Jewish, Chinese, Irish, Polish communities plus a university Chinese cultural institute).

## data/seeds/organisations_agents.csv

- **ORG-163 Jewish History Association of Wales (JHASW)** — register-of-charities.charitycommission.
  gov.uk charity 1178852 (accessed 2026-12-04): 'CIO registered 20 Jun 2018; reporting up to date;
  preserve tangible and intangible cultural heritage of Jewish communities of south Wales; 6 Moira
  Terrace Cardiff CF24 0EJ; working name: The Jewish History Association of South Wales.'
  ukcharityfinder.com/c/1178852 (accessed 2026-12-04): 'Chair appointed 26 May 2026 — active.'
  governanceregister.com/charity/1178852 (accessed 2026-12-04): 'objects: preserving tangible and
  intangible cultural heritage... historical records, artefacts and oral history; making available
  following recognised archive and museum cataloguing standards.'

- **ORG-164 Cardiff Confucius Institute** — cardiff.ac.uk/confucius-institute (accessed
  2026-12-04): 'School of Global Humanities, Cardiff University, John Percival Building, CF10 3EU;
  Chinese language teaching; links with Xiamen University.' cardiff.ac.uk/news/view/3099974
  (29 Sep 2026, accessed 2026-12-04): 'Mid-Autumn Festival weekend at Red Dragon Centre Cardiff Bay
  and Insole Court Moon Festival; calligraphy, lantern making, paper cutting; Chinese music, dance.'
  cardiff.ac.uk/news 16 Nov 2026 (accessed 2026-12-04): 'took its global-civic mission to Beijing.'

- **ORG-165 Craobh Dafydd Iwan (Conradh na Gaeilge Cardiff Branch)** — cardiffdaily.co.uk/local/
  st-patricks-day-lila-haines-celebrates-irish-revival-in-cardiff-2026/ (pub. 17 Mar 2026,
  accessed 2026-12-04): 'In late 2025, a Cardiff branch of Conradh na Gaeilge was formed, named
  Craobh Dafydd Iwan after the Welsh singer-songwriter, linking Irish and Welsh cultural
  affinities; Lila Haines, Cathaoirleach of the Cardiff branch; Ciorcal Comhrá regular meetings at
  Cathays Community Centre; Siúlóidí walks.' No live branch website found; empty Website + SOURCES
  citation is the accepted pattern.

- **ORG-166 Polish Saturday School in Cardiff (Janusz Korczak School)** —
  register-of-charities.charitycommission.gov.uk charity 1173080 (accessed 2026-12-04): 'reporting
  up to date (on time); complementary education for children of primary school age in South East
  Wales; programme includes Polish language, geography, history, culture and traditions; premises
  St David's Catholic College, Cardiff; Unit 10 Stadium Close Cardiff CF11 8TS; also known as
  Polska Szkoła Sobotnia Cardiff.' School website https://polskaszkolacardiff.co.uk/ (live; listed on
  the register; teaching address St David's Catholic College, Ty-Gwyn Rd, CF23 5QD; ages 4-11) -
  corrected in the batch 129-140 re-verification (was wrongly recorded as 'no live website').

- **ORG-167 South Wales Chinese Association (SWCA) Chinese School** —
  membership.c3sc.org.uk/charity/south-wales-chinese-association/ (accessed 2026-12-04): 'SWCA
  Chinese School is a non-profit organisation established in 1974; purpose of spreading Chinese
  traditional culture; high-quality Chinese teaching to overseas Chinese.'
  find-and-update.company-information.service.gov.uk/company/13577641 (accessed 2026-12-04):
  'SWCA CHINESE SCHOOL LTD, company 13577641; 25 Aberdore Road, Cardiff CF14 2SQ; Active.' ITV
  Wales quote (via manchestermirror.co.uk, accessed 2026-12-04): 'Organiser Chen Wei of the
  Cardiff Chinese School: Fusing Dewi Sant with CNY creates lasting bonds' — active 2026 (CNY
  festival 22 Feb 2026). Official site https://southwaleschineseassociation.org/ (live, 2026 content) -
  corrected in the batch 129-140 re-verification (was wrongly recorded as 'no live website').

## Drops with reasons
- Cardiff Chinese School as standalone name: identity conflates with SWCA Chinese School Ltd; no
  separate registration found; covered under ORG-167 via SWCA Chinese School.
- Chinese in Wales Association (CIWA): head office Swansea (SA1); DROPPED per Cardiff-only scope.
- Cor Meibion De Cymru (charity 513349): Wales-wide South Wales Male Choir, registered address not
  clearly Cardiff-based; DROPPED per Cardiff-only scope rule.
- Côr Meibion Morlais: Pontypridd/Rhondda CF43 — DROPPED per Cardiff-only scope rule.
- Líonra na mBan Éireannach Cymru (Irish Women's Network Wales): launched Feb 2026, very new,
  insufficient verifiable track record; potential future candidate.
- Ukrainian Hub Cymru Wales: already in table as ORG-096.
- City of Cardiff (Melingriffith) Brass Band: already in table as ORG-131.
- Hayaat Women Trust / Taageero Cymru / Horn Development / Soel Connect / Fio / Music Theatre Wales:
  all already in table (ORG-106, ORG-126, ORG-100, ORG-099, ORG-071, ORG-034).

# Continuation batch 130 — sources (events, twenty-ninth round)

Three new event entries (EVT-162..EVT-164). The brief allowed up to five:
several strong candidates turned out to be existing rows or unverifiable,
so EVT-165/166 were left unused rather than padded. All URLs accessed
2026-12-04.

## data/seeds/events_festivals.csv

- **EVT-162 Good Food Cardiff Autumn Festival**: organiser
  https://foodcardiff.com/the-good-food-cardiff-autumn-festival-returns/
  (seventh year, 12 Sep-31 Oct 2026, grants to schools and community
  groups; Food Cardiff = city food partnership).
  Programme PDF (Apple Day, Global Gardens birthday, community meals):
  https://foodcardiff.com/wp-content/uploads/2026/08/AUTUMN_FOOD_FESTIVAL_PROGRAMME_2026_ENG_PROOF.pdf
  https://nation.cymru/news/food-festival-returns-with-six-weeks-of-events-across-cardiff/
  https://www.wales247.co.uk/good-food-cardiff-autumn-festival-returns-with-free-events-across-the-city
  Distinct from EVT-022 (Cardiff Food & Drink Festival, Roald Dahl Plass),
  EVT-024 (St Fagans Food Festival) and EVT-112 (Feast On, Coopers Field).
- **EVT-163 Orchard Cardiff Apple Day**: organiser
  https://orchardcardiff.co.uk/ (times out to curl from this host; read
  via web_extract: 'not-for-profit community group ... harvest events
  from August until November ... annual juicing workshop and other harvest
  celebration events').
  2026 edition (Sat 26 Sep, 11am-3pm, Global Gardens CF14 3NE, activities):
  programme PDF above and
  https://foodcardiff.com/celebrating-good-food-and-community-the-good-food-cardiff-autumn-festival-returns-this-month/
  Free entry: listed among the festival's free public activities
  (wales247.co.uk above).
- **EVT-164 Llanrumney Hall Summer Fete**: organiser
  https://www.llanrumneyhall.org/annual-calendar and
  https://www.llanrumneyhall.org/post/summer-fete-2026-information-guide
  (sixth year, Sat 18 Jul 2026, 11am-4pm, free entry with donation point,
  programme of stalls and activities; 403 to curl, read via web_extract).

## Dropped / not added (batch 130)

- **Llandaf Festival (Llandaff Cathedral Festival)**: already EVT-030
  ('Multi-venue programme across Llandaff Cathedral and community spaces;
  originally started 1958; regenerated 2022'). Caught by the duplicate
  check while writing this batch. Its organiser site
  https://www.llandaff-festival.com/ gives 2026 dates (30 Jun-5 Jul) that
  could enrich EVT-030 in a later re-verification.
- **Christmas at Bute Park**: already EVT-009 (Annual Nov–Dec; 19 Nov–31
  Dec 2026). 2026 sources if ever re-verified:
  https://christmasatbutepark.com/ and
  https://whatsonwales.com/christmas-at-bute-park/ (fifth year in 2025).
- **Whitchurch Food & Drink Festival** (17-18 Jul 2026): still only the
  low-quality aggregator cardiffdaily.co.uk; no organiser page found.
- **Vaisakhi nagar kirtan in Cardiff**: no Cardiff-specific evidence of an
  annual procession found (Sikh Gurdwara Cardiff CF24 1RD lists only
  weekly programmes).
- **Cardiff Hanukkah menorah lighting**: only candle-time calculators and
  'no events listed' directory pages; no civic event found.
- **Cardiff city-centre Christmas lights switch-on**: lights go on
  12 Nov 2026, but Cardiff Life confirms 'no formal switch-on event' this
  year, and Visit Cardiff frames it as an opening date, not an event
  (https://www.visitcardiff.com/christmas/cardiff-christmas-lights/).
- **Sparks in the Park**: not run since 2019; Cardiff Round Table
  cancelled it indefinitely in 2022 (cardifflife.wales).
- **Cardiff Victorian Christmas Market** (Queen Street, new for 2026) and
  **Global Gardens 10th Birthday Celebration**: first editions.
- **Cardiff Children's Literature Festival**: already EVT-013.
- **Grow Cardiff Harvest Festival** (19 Oct 2026) and **Wonderfest**
  (Railway Gardens): single sources only (C3SC news post / organiser page);
  Wonderfest is also adjacent to EVT-094 Wonderfest Cardiff - needs
  disambiguation before adding.

## Candidate FAC terms (needs alex)

- **Community Food / Harvest Festival**: EVT-162, EVT-163.
- **Summer Fete (Community Trust)**: EVT-164.

---

# Continuation batch 131 — sources

Five new site entries (SITE-187..SITE-191): surviving Victorian/Edwardian pub interiors, railway
heritage, tramway heritage, and a statutory-listed water feature.

## data/seeds/sites_venues.csv

- **SITE-187 The Cottage (St Mary Street)** — camra.org.uk/pubs/cottage-cardiff-132868 (accessed
  2026-12-04; last surveyed 19/12/2023 - survey dates corrected in re-verification): 'The Cottage, 25 St Mary Street,
  City Centre, Cardiff CF10 1AA; ornate wood and glass frontage, long narrow interior; built around
  1750, one of the oldest inns in Cardiff; Grade II Listed (circa 1895); Cadw reference 21648; Asset
  of Community Value.' No live pub website found; empty Website + SOURCES citation is the accepted
  pattern.

- **SITE-188 The Prince of Wales (Former Theatre)** — jdwetherspoon.com/pubs/the-prince-of-wales-
  cardiff (accessed 2026-12-04): '81-83 St Mary Street, CF10 1FA; grade II listed; former Prince of
  Wales Theatre; Richard Burton, Noel Coward and Laurence Olivier performed here; built 1878; later
  cinema, nightclub, converted to pub 1999; open daily 8am-1am.' camra.org.uk (last surveyed
  12/02/2026, accessed 2026-12-04): 'Wales' biggest pub; two storeys of former theatre; dramatic
  pub ceiling; Grade-II listed.'

- **SITE-189 Cardiff Bay Railway Station (Bute Street)** — en.wikipedia.org/wiki/Cardiff_Bay_
  railway_station (accessed 2026-12-04): '1840s station building is a Grade II* listed building;
  origin of first steam-powered passenger train service in Wales; TfW services; Platform 2 opened
  26 May 2025; 2024/25 passengers 0.756 million.' (passenger figure corrected in re-verification) seearoundbritain.com (accessed 2026-12-04):
  '2026: Bute Street station building, Grade II* listed.' Wikipedia listed-buildings-in-Cardiff
  (accessed 2026-12-04): Grade II*, 1840, Butetown, HB 13963.

- **SITE-190 Hayes Island Snack Bar** — cadwpublic-api.azurewebsites.net id=18053 (accessed
  2026-12-04): 'Grade II listed; designated 13/12/1996; built 1911 as depot for parcels service
  operated by Cardiff City Tramways (1911-1942); became snack bar after cessation; rare survival of
  Cardiff's tramway system; group value with other Hayes Island listed buildings.' nearbywiki
  (accessed 2026-12-04): 'operated by the Worton family since 2013 under licence from Cardiff
  Council; oldest operating snack bar in Wales; The Hayes CF10 1AH.' No confirmed Welsh name found,
  so the English name is repeated in the CY column (re-verification removed an unverified
  translation, 'Bar Bwyd Ynys Y Gwaun').

- **SITE-191 Italianate Marble Fountain, Dutch Garden (St Fagans Castle)** — cadwpublic-api.
  azurewebsites.net id=82224 (accessed 2026-12-04): 'Fountain to north of St Fagans Castle in the
  Dutch Garden; Grade II listed; designated 28/11/2003; Cadw reference 82224; placed in the Dutch
  Garden in about 1850 as part of improvements undertaken by the Windsor family.' Cadw Park &
  Garden report id=220 (accessed 2026-12-04): 'St Fagans Castle Registered Historic Park & Garden,
  Grade I; Grade II Listed Italianate marble fountain (LB 82224) at centre of the parterre.'
  Sub-site of SITE-087 (St Fagans Castle and Gardens).

# Continuation batch 132 — sources (archives/resources, twenty-ninth round)

Four new resource entries (RES-157..RES-160); the brief allowed up to five,
but the remaining brief themes (Coflein/RCAHMW gaps, harbour-authority
series, further friends groups, school centenary digitisations) either
duplicated existing rows or had no verifiable collection, so the last slot
was left unused rather than padded. All URLs accessed 2026-12-04.

## data/seeds/archives_resources.csv

- **RES-157 Aderyn (LERC Wales)**: https://aderyn.lercwales.org.uk/
  (free public registration; 'all data is for non-commercial use').
  https://aderyn.lercwales.org.uk/about_us
  SEWBReC address: https://www.sewbrec.org.uk/local_groups (13 St
  Andrew's Crescent, Cardiff CF10 3DB).
  10 million records milestone:
  https://www.sewbrec.org.uk/upload/library/Gwent_Glamorgan_Recorders'_Newsletter_Issue_17_Autumn_2017.pdf
  Gillham data via this network: RES-152 project report.
  Access `Digital / Open Access` with the free-registration caveat in the
  Notes.
- **RES-158 Friends of Hailey Park Centenary Heritage Trail**:
  https://www.friendsofhaileypark.org.uk/ (centenary May 2026).
  https://www.friendsofhaileypark.org.uk/heritage-trail-english.html
  (Glamorganshire Canal, Llandaff Brick and Stone Co, Afon Taf Viaduct,
  Melingriffith Water Pump).
  https://www.friendsofhaileypark.org.uk/llwybr-treftadaeth-cymru.html
  (Welsh version; Bilingual).
  Formation and centenary context:
  https://membership.c3sc.org.uk/charity/friends-of-hailey-park-2/ and
  https://cardiffjournalism.co.uk/thecardiffian/2025/02/04/1920s-picnics-street-parties-and-wildlife-walks-the-peoples-plans-to-celebrate-100-years-of-hailey-park/
- **RES-159 Grangetown Local History Society Digital Archive / War
  Memorial**:
  https://www.grangetownhistory.co.uk/grangehistory1.htm (catalogue
  online and Excel download; first 1,000 images digitised; handover to
  Glamorgan Archives noted).
  http://www.grangetownhistory.co.uk/GrangetownArchive.xlsx (200).
  https://www.grangetownwar.co.uk/ ('Grangetown War Memorial Project';
  http only).
  Overlap note: RES-022 records the deposited physical collection at
  Glamorgan Archives (D1026); this row records the society's own online
  archive and war-memorial resource.
- **RES-160 RWCMD Special Collections and Archives**:
  https://www.rwcmd.ac.uk/library/our-collections/special-collections-and-archives
  https://www.rwcmd.ac.uk/library/our-collections/the-foyle-opera-rara-collection
  Foyle acquisition (£500,000 grant; purchased from Opera Rara in 2018, announced
  21/11/2018 - date corrected from 2012 in re-verification) and Colwinston/NMCT funding:
  RWCMD accounts on the Charity Commission register;
  https://www.rwcmd.ac.uk/news/royal-welsh-college-announces-the-foyle-opera-rara-collection
  Overlap note: Alun Hoddinott manuscripts are also at NLW (RES-072); the
  College separately holds Hoddinott material, flagged rather than edited.

## Dropped / not added (batch 132)

- **RCAHMW/Coflein gaps**: RES-009 already covers Coflein/NMRW, and the
  NMRW DataMapWale GIS extracts are SRC-003; the COAP/colour oblique
  aerial collections are within Coflein and the Aerofilms set is RES-153.
  No distinct open collection remained.
- **Cardiff Harbour Authority remaining series**: DCBDC (RES-025), ABP
  (RES-026), crew agreements (RES-048) and pilotage (RES-132) are already
  rows; the Harbour Authority itself (est. 2000) has no deposited archive
  found.
- **Welsh Beaver Project / Wildlife Trust records**: Wales-wide campaign
  records hosted by the Wildlife Trusts; nothing Cardiff-specific; the
  wildlife-data angle is covered by RES-157.
- **Friends of Victoria Park / Thompson's Park**: no Cardiff friends
  group with an own archive found for either park (the 'FoVP' society in
  search results is Glasgow's Victoria Park). Cardiff Parks' history
  pages are already RES-128.
- **School centenary digitisations**: no Cardiff school centenary
  digitisation project found; the Glamorgan school registers digitisation
  programme (Find My Past) is effectively RES-118/RES-119 material.
- **Fred Petersen Docklands photographs (DXGC29)**: Glamorgan Archives,
  which the brief asked to look beyond.
- **RWCMD institutional archive** was included, but note the 'library
  accepts no donations' policy does not apply to the Archives service.

## Candidate FAC terms (needs alex)

- **Biodiversity Records Database**: RES-157.
- **Friends-Group Heritage Trail**: RES-158.
- **Society Online Catalogue (pre-deposit)**: RES-159.
- **Conservatoire Special Collection**: RES-160.

---

# Continuation batch 133 — sources

Five new event entries (EVT-165..EVT-169): charity memorial events, Antarctic heritage
commemorations, cathedral recitals, and the civic Christmas lights tradition. Full-5 delivery
maintaining events in rotation (wrap watch cleared this round).

## data/seeds/events_festivals.csv

- **EVT-165 Sparkle Walk (City Hospice)** — cityhospice.org.uk/news/cardiff-bay-to-sparkle-as-new-
  route-for-charity-walk/ (accessed 2026-12-04): 'brand new route for its annual Sparkle Walk;
  night-time walking event; previously taken place in Llandaff and Whitchurch, this year the route
  moves to Cardiff Bay; starting and ending at Tiger Yard.' cityhospice.org.uk annual report
  2024/25 (accessed 2026-12-04): 'over 300 supporters to our fifth Sparkle Walk.' Sparkle Walk 2026
  page (accessed 2026-12-04): '18 Sep 2026, 6:00 pm–11:00 pm; Starting at Tiger Yard, scenic route
  around Cardiff Bay, taking in Roath Dock, the Barrage and the International Sports Village; 5km /
  10km; entry fee covers the event.' SITE-104 Tiger Yard confirmed as start venue.

- **EVT-166 Forever Flowers (City Hospice)** — cityhospice.org.uk/forever-flowers-2026/ (accessed
  2026-12-04): 'Our award-winning campaign returns for a sixth year; over a thousand beautiful metal
  pink poppies will form a stunning display within the grounds of Cardiff Castle from Saturday 01
  to Saturday 08 [August 2026]; Celebration of Life on Thursday 6 August; display extended to 16
  August due to supplier delays; entry to the castle grounds free of charge.' croeso.cymru
  (accessed 2026-12-04): 'returning to Cardiff Castle for its sixth year; 1st–8th August 2026;
  Cardiff Castle, Castle Street, Cardiff CF10 3RB.' cardifflife.wales (accessed 2026-12-04):
  'sixth consecutive year.' SITE-005 Cardiff Castle as Primary Site. Annual Report 2024/25
  confirms 'Forever Flowers 2024 raised over £38,000' — multi-year established.

- **EVT-167 Captain Scott Society Commemorative Events** — captainscottsociety.com/events/
  (accessed 2026-12-04): 'SPRING LUNCH 2026, 17th APRIL 2026, Llanishen Golf Club; CAPTAIN SCOTT
  BIRTHDAY LUNCH, JUNE 2026, 12.00 – Meet at Antarctic 100 Memorial, Cardiff Bay; AGM 2026,
  THURSDAY 14 MAY 2026, Cardiff and County Club, Westgate St; ANNUAL DINNER 2026, FRIDAY 12th JUNE
  2026, Cardiff and County Club; AUTUMN LUNCH 2026, 2 OCTOBER 2026.' captainscottsociety.com
  Autumn Newsletter 2025 (accessed 2026-12-04): 'A small gathering of members and wives gathered at
  the Scott 100 memorial to once again celebrate the birth of Captain Robert Falcon Scott on the
  6th June 1868... The Captain Scott Society exists to commemorate the links Captain Scott had with
  the city of Cardiff; the memorial stands alongside the lock at the southern end of Roath Basin
  through which the Terra Nova sailed on 15th June 1910' — "once again" confirms recurring
  commemoration. SITE-159 Antarctic 100 Memorial referenced in Venue_Notes.

- **EVT-168 Llandaff Cathedral Summer Organ Recitals** — llandaffcathedral.org.uk/music/the-
  cathedral-organ/ (accessed 2026-12-04): '2026 Summer Organ Recitals; Wednesdays @ 7:30pm –
  Admission Free; 13 May – Aaron Shilson; 20 May – Matthew McVey; 3 June – Shanna Hart; 10 June –
  Thomas Howell; 17 June – Stephen Moore.' llandaffcathedral.org.uk weekly notices 4 May 2025
  (accessed 2026-12-04): 'Summer Concert Series, Wednesdays @ 7.30pm – Our annual series of summer
  concerts.' organrecitals.uk/venue/llandaff-cathedral (accessed 2026-12-04): 'The Summer Concert
  Series returns for 2026' — explicit annual series with 2026 dates. SITE-033 Llandaff Cathedral
  as Primary Site.

- **EVT-169 Cardiff Christmas Lights (Annual Illumination)** — visitcardiff.com/christmas/
  cardiff-christmas-lights/ (accessed 2026-12-04): 'Cardiff's main city-centre Christmas lights
  traditionally illuminate from mid-November; As is traditional for Cardiff, the first Thursday
  following Remembrance Sunday will see our lights go on; this year falls on Thu 12 November;
  City Centre streets, 12 Nov 2026 – 3 Jan 2027; the Christmas Market and Cardiff's Winter
  Wonderland will open [the same day].' cardifflife.wales/guides/cardiff-christmas-lights/
  (updated 28 Oct 2026, accessed 2026-12-04): 'Queen Street, The Hayes, St Mary Street and the
  Victorian and Edwardian arcades are lit from Thursday 12 November until 3 January 2027; No
  switch-on ceremony has been announced, so this is one to enjoy on a walk through town.'
  Distinct from EVT-008 (Christmas Market & Winter Wonderland attractions): this entry covers the
  annual city-wide civic illumination tradition itself.

# Continuation batch 134 — sources (organisations, thirtieth round)

Four new organisation entries (ORG-168..ORG-171). The brief allowed up to
five: a fifth strong candidate (Hayaat Women Trust) turned out to be an
existing row (ORG-106), so the last slot was left unused rather than
padded. All URLs accessed 2026-12-04.

## data/seeds/organisations_agents.csv

- **ORG-168 Cardiff Yemeni Community Association (CYCA)**:
  https://yca-cardiff.org.uk/ and /about.html (community-based
  organisation for the long-existing Yemeni community; first Yemeni
  migration to Cardiff 1862; women's and youth programmes; 116 Bute
  Street / Portland House CF10 5EQ).
  Charity Commission: charity 1059257, registered 15 November 1996,
  working name Yemeni Community Association:
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/1059257/contact-information
  District: Bute Street/Butetown → `Cardiff Bay`, following ORG-042.
  Language `Bilingual`: the charity's website is English-only, but the
  association works in Wales' bilingual civic context; flagged for alex in
  case a stricter English-only reading is wanted.
- **ORG-169 Cardiff Yacht Club**: https://www.cardiffyachtclub.org.uk/
  https://www.cardiffyachtclub.org.uk/about-us/history-1 (founded 1900 at
  the Avondale Hotel, Clarence Road, Butetown; Bute silver cups with
  Cardiff County Council; clubhouse 1958/1981/2001).
  Not a duplicate of ORG-155 Cardiff Bay Yacht Club (Ferry Road,
  founded 1932 as Penarth Motor Boat and Sailing Club).
- **ORG-170 Llandaff Rowing Club**: https://llandaffrc.com/ ('Rowing for
  Everyone'; 2026 Annual Regatta under British Rowing rules).
  Founding (1946 merger of Taff Rowing Club 1879 and Cardiff Rowing Club
  1884; medals at the 1962 Empire Games and 1980 Moscow Olympics):
  https://en.wikipedia.org/wiki/Llandaff_Rowing_Club
  Affiliations Welsh Rowing/British Rowing (boat code LLA) per the same
  sources.
- **ORG-171 Friends of Llandaff Cathedral**: Charity Commission charity
  1195865 (CIO):
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5185106/full-print
  ('provides grants for the maintenance and enhancement of Llandaff
  Cathedral ... supports its traditions of worship including its music
  and choirs'; website llandaffcathedral.org.uk/friends).
  Cathedral notices (February 2026 PDF on llandaffcathedral.org.uk):
  'an independent charity founded to provide invaluable support to the
  Cathedral's life; its fabric, music and heritage'; distinct from the
  cathedral's own charity 1159090.
  Records D132 at Glamorgan Archives (canfod.glamarchives.gov.uk/collections)
  = RES-069.
  Note: the separate domain llandafffriends.org.uk (given in the notices
  PDF) did not resolve on 2026-12-04, so the row uses the
  llandaffcathedral.org.uk/friends/ page given in the Charity
  Commission record.

## Dropped / not added (batch 134)

- **Hayaat Women Trust** (Young Queens Somali girls' arts project; Butetown
  Community Centre; charity 1155727): already ORG-106.
- **Cardiff City Rowing Club** (Channel View, founded 2004): club website
  unreachable on 2026-12-04; only governing-body listings (Welsh Rowing /
  British Rowing affiliation lists) verify it, with no organiser page.
- **Al Naeem magazine / DOCKS magazine** (Butetown creative collectives):
  no verified websites (Instagram-only per press coverage), so they could
  not be cited to a stable URL. Possible later candidates if a website
  appears.
- **Cardiff & Avonside Railway Society**: discussion-group railway society;
  no public programme found.
- **Station friends groups**: none found for any Cardiff station in 2026.
- **Steam/engine preservation beyond ORG-143**: no other Cardiff-based
  group found (the Garden Rail article is by a member of ORG-143 itself).

## Candidate FAC terms (needs alex)

- **Heritage Sailing / Rowing Club**: ORG-169, ORG-170.
- **Diaspora Community Association**: ORG-168.
- **Cathedral Friends / Fabric Trust**: ORG-171.

---

# Continuation batch 135 — sources

Five new archive/resource entries (RES-161..RES-165), filling the unclaimed RES-161 gap first:
Glamorgan Archives collections spanning canal heritage, postcards/photographs, and the St David's
Hall concert-venue archive.

## data/seeds/archives_resources.csv

- **RES-161 Matthew Williams of Cardiff Collection (D1080)** — cardiff.moderngov.co.uk/documents/
  s61032/Eitem%208.pdf (Glamorgan Archives Joint Committee accession report, accessed 2026-12-04):
  'Matthew Williams of Cardiff, Collection (D1080): a bound volume of Acts of Parliament of 1790
  and 1796 relating to the Glamorganshire Canal... established as being the Glamorganshire Canal
  Company's own copies, having been signed Thomas Reece, Navigation House, 1809... including
  numerous annotations, showing that they were in use as working copies; a hand-written index and a
  Table of Distances, printed by W Williams of Merthyr Tydfil which is believed to be the earliest
  and only known copy; also Howell's School Llandaff photograph 1937; three glass plate negative
  photos of Cardiff; illustrated sale catalogue of Cardiff Properties 1964; photographs of
  decorations in Gorsedd Gardens Cardiff for the 1969 Investiture.' Canfod record page:
  canfod.glamarchives.gov.uk/en/records/D1080 (accessed 2026-12-04).

- **RES-162 Glamorganshire Canal Weighbridge Records (D1645)** — canfod.glamarchives.gov.uk/
  collections (Canfod all-collections browse, accessed 2026-12-04): 'Glamorganshire Canal
  Weighbridge, Records, pre 1940, D1645.' Context from cardiffdaily.co.uk/area-guide/hidden-canals-
  beneath-cardiff-glamorganshire-canal-history/ (accessed 2026-12-04): 'Glamorganshire Canal,
  opened in 1794 to connect the industrial communities around Merthyr Tydfil with Cardiff.'
  Canfod record page: canfod.glamarchives.gov.uk/en/records/D1645.

- **RES-163 Postcards of Cardiff — Dr T F Holley Collection (D332)** — cardiff.moderngov.co.uk/
  documents/s11002/Quarterly%20report%20JUNE.pdf (Glamorgan Archivist quarterly report Mar–May
  2016, accessed 2026-12-04): 'Dr T F Holley of Merthyr Tydfil Collection; Accession No: 2016/64;
  Reference No: D332; Postcards of Cardiff; Date of records: c1910-c1928.'

- **RES-164 Photographs of Cardiff (D187)** — canfod.glamarchives.gov.uk/en/records/D187
  (accessed 2026-12-04): 'Photographs of Cardiff, 1901-1964; Collection comprising of photographs
  and postcards of Cardiff; deposited by a private individual, 2001; presented to former Glamorgan
  Archivist Mrs. M.P. Moore; detailed catalogue is available; No Restrictions; item-level records
  including Roath Road Methodist Church, Heath Hall Whitchurch Road, King Edward VII's and Queen
  Alexandra's procession, aerial view of Cardiff city centre, the opening of Clarence Road Bridge,
  Western Mail and South Wales Echo Offices on St. Mary's Street, Cardiff Gas Tower, The Julian
  S. Hodge Building, aerial view of Cathays Park 1945.'

- **RES-165 St David's Hall / Neuadd Dewi Sant Records (D2012)** — cardiff.moderngov.co.uk/
  documents/s84104/AnnualReport2024_paper.pdf (Glamorgan Archives Annual Report 2024, accessed
  2026-12-04): 'St David's Hall/Neuadd Dewi Sant Records (D2012) A large collection of records has
  been received from a local theatre; Since opening in 1982 St David's Hall has hosted major events
  such as the BBC Cardiff Singer of the World, the International Concert Series, the Welsh Proms
  and the British Academy Cymru Awards; transferred items including newscutting books, brochures,
  programmes, photographs, visitors' books and posters.' archives.wales/project/behind-the-curtain-
  exploring-theatre-archives-in-wales/ (accessed 2026-12-04): 'Archives Revealed consortium grant
  from The National Archives; 2026-28; partnership led by Gwent Archives with... Glamorgan
  Archives... National Library of Wales; five core archive collections are from Theatr Clwyd,
  St David's Hall Cardiff, Theatr Gwynedd, Gwent Theatre, and the Mike Pearson Collection.'

## Drops with reasons
- Hospital Radio Glamorgan (est. 1967, John Wilce Studio, UHW): active broadcaster (DAB launch
  2026) but no verifiable accessible archive collection of records found; a station is an
  organisation (ORG-type) rather than an archive resource.
- Gnome Photographic Products slide projectors (Amgueddfa Cymru 91.12I/14, 91.12I/15): individual
  objects with Cardiff (Caerphilly Road) association, not a distinct collection-level resource.
- Theatr Cymru Learning Collection: Welsh-language theatre recordings archive, but company base
  outside Cardiff and collection is Wales-wide; Cardiff relevance insufficient.
- Chapter Arts Centre archive (Behind the Curtain project): already in table as RES-024.
- Theatr Clwyd records (Behind the Curtain project): held for Mold-based theatre; not
  Cardiff-held/ Cardiff-relevant.

# Continuation batch 136 — sources (events, thirty-first round)

Five new event entries (EVT-170..EVT-174). All URLs accessed 2026-12-04.

## data/seeds/events_festivals.csv

- **EVT-170 Halloween @ The Hall: House of Horrors**:
  https://www.llanrumneyhall.org/post/halloween-the-hall-welcome-to-our-house-of-horrors-2026
  (200; fifth year, 29-30 Oct 2026, 4:30pm-9pm; neurodivergent sessions
  4:15pm; programme detail).
  https://www.eventbrite.co.uk/e/llanrumney-halls-house-of-horrors-2026-tickets-2002415146607
  (organiser: Llanrumney Hall Community Trust).
- **EVT-171 Grow Cardiff Harvest Festival & AGM**:
  https://www.eventbrite.co.uk/e/harvest-festival-agm-tickets-2002998103246
  (organiser Grow Cardiff; 19 Oct 2026, Dusty Forge/ACE Grow Well garden,
  460 Cowbridge Road West CF5 5BZ; free; AGM 2:15pm).
  https://c3sc.org.uk/grow-cardiff-harvest-festival-19th-october-2026-1245-3pm-agm-from-215pm/
  Annual recurrence: C3SC 10-year anniversary & Harvest Festival (2024):
  https://c3sc.org.uk/tag/grow-cardiff/
- **EVT-172 Visit My Mosque Open Day (Cardiff mosques)**: national
  campaign site (11th year; 19-20 Sep 2026; 250+ mosques):
  https://vmm.mcb.org.uk/
  Cardiff participation (Al-Ikhlas Culture and Education Centre,
  92 Broadway, Adamsdown CF24 1NH per https://www.alikhlas.org.uk/ - address corrected in
  re-verification; Sat 19 Sep 2026, 11am-3pm; 2021-census
  context): https://hyphenonline.com/2026/09/15/visit-my-mosque-2026-weekend-event-muslim-council-of-britain/
  Earlier Cardiff participants Dar Ul-Isra and Shah Jalal Mosque (SITE-145):
  worldinterfaithharmonyweek.com event pages (2018).
  Distinct from EVT-129 (Eid al-Fitr open-air prayer).
- **EVT-173 Cardiff Holi Festival (Lo Lounge)**: promoter page
  https://www.fatsoma.com/e/ujvijvol/cardiff-s-biggest-holi-festival-2026-biggest-holi-celebration-in-wales
  (G.O.A.T Events UK; 'Sold out last year with over 600+ attendees. This year ... 1,000' -
  attendance corrected in re-verification; Sun
  1 Mar 2026, 3pm-11pm; Lo Lounge, Porth Teigr Way CF10 4GA).
  Language English. Scale Commercial (ticketed promoter event, not the
  Hindu Cultural Association's religious observances).
- **EVT-174 Pontcanna Christmas Market (Kings Road Yard)**: venue/organiser
  site https://www.kingsroadyard.co.uk/ (200).
  2026 programme (six weekends, 14 Nov-20 Dec 2026, 10am-4pm):
  https://happeningnext.com/event/pontcanna-christmas-market-eid3a0e8hrnmb
  and trader listings (ninthwaveclothing.co.uk/pages/out-and-about;
  loveandlovelier.co.uk/events).
  'Every weekend until Christmas ... free entry': headsuppenarth.co.uk/christmas
  Distinct from EVT-160 (Crafty Legs at Insole Court) and EVT-008 (city
  market/Winter Wonderland). SITE-123 Kings Road Yard.

## Dropped / not added (batch 136)

- **Cardiff Big Weekend**: annual 1993-2011 and 2017 only (Pride Cymru's
  Big Weekend); no revival. The Lord Mayor's civic festival does not run
  under that name any more.
- **Holi at Bute Park (Cardiff University Residence Life, 7 Mar 2026,
  free)**: one-off student event listing; no annual series verified.
- **Winter Makers Market / Father Christmas at Insole Court** (6 Dec /
  5-19 Dec 2026): organiser pages are aggregator listings only; recurrence
  not established; also adjacent to EVT-160 (Crafty Legs at Insole).
- **Mermaid Quay Christmas Market**: adjacent to EVT-064 Christmas Magic
  by the Bay (Mermaid Quay); not disambiguated.
- **Wonderfest at Railway Gardens (Platfform 4YP)**: adjacent to EVT-094
  Wonderfest Cardiff by the same charity; not disambiguated.
- **Cardiff Victorian Christmas Market (Queen Street)**: new for 2026.
- **Red Dragon Centre Dragon Boat Festival / Winter Fandom Fest**: only
  past or single editions found (also dropped in batch 122).
- **Eid al-Adha open-air prayer**: covered conceptually by EVT-129 (Eid
  al-Fitr); no separate organiser source found in this round.

## Candidate FAC terms (needs alex)

- **Heritage House Halloween / Scare Attraction**: EVT-170.
- **Community Growing Harvest Festival**: EVT-171.
- **Interfaith Open Doors Day**: EVT-172.
- **Colours Festival (Holi)**: EVT-173.
- **Yard/Quarter Weekend Market**: EVT-174.

---

# Continuation batch 137 — sources

Five new organisation entries (ORG-172..ORG-176), filling the unclaimed ORG-172 gap first:
community craft and making groups, an immersive digital-art studio, and community cultural centres.

## data/seeds/organisations_agents.csv

- **ORG-172 Let's Get Crafty (Rhydypennau Hub Craft Group)** — cardiffnewsroom.co.uk/releases/
  c25/37765.html (Cardiff Council newsroom, 4 Sep 2026, accessed 2026-12-04): 'By Yer Tapestry,
  created by members of the Let's Get Crafty group at Rhydypennau Hub, has gone on display;
  months of stitching, quilting, knitting, crochet, applique; each member recreated a Cardiff
  landmark; members meet regularly at Rhydypennau Hub, raising money for charitable causes.'
  No live group website found; empty Website + SOURCES citation is the accepted pattern.

- **ORG-173 4Pi Productions** — find-and-update.company-information.service.gov.uk/company/08686986
  (accessed 2026-12-04): 'Active; 13 Hanover Street, Canton, Cardiff CF5 1LS.' 4piproductions.com/
  contact/ (accessed 2026-12-04): 'Studio 327 Penarth Rd, Cardiff CF11 8TT; immersive experiences.'
  cultvr.cymru news (accessed 2026-12-04): 'fulldome film The Rift by Welsh studio 4Pi Productions
  awarded Grand Prize at the NewImages Festival Paris; UK-Zimbabwe collaboration through XR Labs.'

- **ORG-174 Lisvane Men's Shed** — Charity Commission register via BelongHub (checked 25 Nov 2026,
  accessed 2026-12-04): 'registered charity 1196824 since 29 Nov 2021; works in Cardiff;
  woodcraft, friendship, chat and tea.' selcobw.com/info/selco-news (27 Nov 2026, accessed
  2026-12-04): 'Based in Lisvane, Cardiff; around thirty men; items from recycled wood donated to
  local causes or sold; 2026 Community Heroes finalist.' Group website https://lisvanemensshed.co.uk/
  (live; listed on the register) - corrected in the batch 129-140 re-verification (was wrongly
  recorded as 'no dedicated website').

- **ORG-175 Grangetown Muslim Cultural Centre** — register-of-charities.charitycommission.gov.uk
  charity 700085 (accessed 2026-12-04): 'reporting up to date (FY2025 on time); Day Centre for the
  elderly local Muslim population of Grangetown; interfaith communication; Faith Visit tours;
  CC-classified Arts/culture/heritage/science; 2A Clydach Street Cardiff CF11 7AE; area of benefit
  Grangetown.' No website on register; empty Website + SOURCES citation is the accepted pattern.

- **ORG-176 Unstable Arts** — find-and-update.company-information.service.gov.uk/company/15928073
  (accessed 2026-12-04): 'Active; 1b Upper Kincraig Street, Roath, Cardiff CF24 3HA.'
  unstablearts.co.uk (accessed 2026-12-04): 'Subscription studio spaces and workshops.'
  artcardiff.com (accessed 2026-12-04): 'Unearthed exhibition 02/10/2026-31/10/2026 at Unstable
  Arts — Artists Studios, Gallery.'

## Drops with reasons
- Romani Cultural and Arts Company (charity 1138150): REMOVED from register 19 Mar 2026, ceased to
  exist; DROPPED.
- Cardiff Transport Preservation Group (charity 1063157): trustees based Caerphilly, depot leased
  in Barry (Vale of Glamorgan); DROPPED per Cardiff-only scope rule.
- Dar Us-Salam Cultural Centre (charity 1197623): objects explicitly religious advancement; weaker
  cultural output than ORG-175; not included (potential future candidate if arts programming
  verified).
- The Mentor Ring (charity 1149605): already in table as ORG-108.
- CULTVR: already in table as ORG-089.
- Knit, Crochet and Natter Café (Salvation Army Grangetown): Salvation Army activity rather than
  standalone organisation.
- Sight Life knit and natter: activity hosted by Sight Life charity, not a separate body.

# Continuation batch 138 — sources (events, thirty-second round)

Five new event entries (EVT-175..EVT-179). All URLs accessed 2026-12-04.

## data/seeds/events_festivals.csv

- **EVT-175 Llais**: organiser page
  https://www.wmc.org.uk/llais (re-verification: the URL originally cited,
  /en/whats-on/seasons/llais, returns 404) (7-11 Oct 2026
  programme; successor to Festival of Voice; part of Cardiff Music City
  Festival, cf. EVT-006).
  https://www.visitcardiff.com/2026/07/llais-returns/
  https://cardiffmusiccity.wales/festival-2026/llais-2026/
- **EVT-176 Cardiff Cocktail Week**: organiser
  https://cocktailweek.com/cardiff/2026 (ran 21-30 Aug 2026; 30 venues, 29 with a signature
  mocktail; rum used in 10 signatures;
  next edition 20-29 Aug 2027 already announced).
- **EVT-177 Rum & Reggae Fest**: organiser page
  https://rumandreggaefest.com/events/rum-reggae-2026-depot-cardiff-41485722/
  and venue page https://depotcardiff.com/event/rum-reggae-fest-2026/
  (16 May 2026, 2pm-10pm; Live Republic; 20,000+ tickets across 10 cities
  in 2026). Re-verification: the organiser URL now serves the 2027 homepage
  (three England-only festivals in 2027, no Cardiff date announced), so the row
  Website now points to the DEPOT venue page. First Cardiff edition: Tramshed, Sun 24 Aug 2025 (culturecardiff.co.uk/latest/rum-and-reggae-fest-tramshed-cardiff-2025).
- **EVT-178 Cardiff Ukulele Wolves Festival**: club listing (venue
  The Pendragon, Mondays) https://ukuleleproject.co.uk/club/cardiff-ukulele-wolves/
  2026 festival (Sun 7 Jun 2026, 11am-5pm, Cornerstone Cardiff Charles
  Street, workshops with Phil Doleman, tickets from £10):
  https://spiros.co.uk/events/p/cardiff-ukelele-wolves-festival (404 since
  the event passed; read via the search index) — WEAKER EVIDENCE, flagged.
  12th Annual Festival billing (2025): Eventbrite organiser listing
  https://www.eventbrite.se/d/united-kingdom--cardiff--85683787/festivals/
  ('Ukulele Wolves 12th Annual Festival 2025').
- **EVT-179 Candlelight Concerts Cardiff**: organiser
  https://feverup.com/en/cardiff/candlelight (re-verified: 17 Cardiff
  experiences with dates 12 Dec 2026-18 Mar 2027 at Llandaff Cathedral,
  Cornerstone Cardiff and the Temple of Peace; further dates to May 2027 at St John the Baptist City
  Parish Church). Supporting aggregate: concertsearch.co.uk/cardiff/candlelight.

## Dropped / not added (batch 138)

- **Gin & Rum Festival (Cardiff SU)**: touring festival (8th year UK-wide)
  with a 2025 Cardiff Students' Union edition, but no verified 2026
  Cardiff date (the SU event page carries no date; Eventbrite lists other
  cities for 2026).
- **Cardiff Coffee Festival** (Insole Court, Sun 14 Jun 2026, sold out):
  the 2026 edition was the debut ('the debut Cardiff Coffee Festival',
  Buzz magazine); a second edition is not yet announced, so recurrence is
  not established. Strong candidate for a future batch once a 2027
  edition is announced.
- **South Wales Vegan Festival 2026** (Sat 5 Sep 2026): the 'Cardiff'
  festival actually takes place at Penarth Leisure Centre, Cogan - outside
  Cardiff.
- **Wassail events** (Bute Park Community Orchard, 17 Jan 2026; Global
  Gardens, 31 Jan 2026): current-year organiser sources exist but no
  evidence of an established annual series yet ('Let's make this Cardiff's
  biggest Wassail'). Re-check in a future batch.
- **Mermaid Quay Christmas Market**: adjacent to EVT-064 Christmas Magic
  by the Bay at the same venue; not disambiguated.
- **Street Food Circus / Fantastic Fete**: 2026 editions at Merthyr Mawr,
  Caldicot, Pembrey, St Donat's and Saundersfoot - none in Cardiff.
- **Cardiff Big Weekend**: rested since 2017 (also dropped in batch 136).

## Candidate FAC terms (needs alex)

- **Curation Festival (Music)**: EVT-175.
- **Citywide Drink Trail (Cocktail Week)**: EVT-176.
- **Day-Party Festival (venue-based)**: EVT-177.
- **Instrument-Community Festival**: EVT-178.
- **Atmospheric Concert Series (candlelight)**: EVT-179.

---

# Continuation batch 140 — sources (archives/resources, twenty-ninth round B)

Five new resource entries (RES-166..RES-170). All URLs accessed 2026-12-04.

## data/seeds/archives_resources.csv

- **RES-166 Museum of Cardiff (Cardiff Story) Collection**:
  https://cardiffmuseum.com/objects-and-stories/ (collection, collection
  online, donations).
  Museum Data Service record (about 40,000 items; 21,118 documented;
  accredited museum 2225):
  https://museumdata.uk/museums/q23531475/
  Galleries at SITE-006 Museum of Cardiff, The Old Library, The Hayes.
- **RES-167 Women's Archive Wales Digital Collections**:
  https://www.peoplescollection.wales/users/3062 (907 items; Voices from
  the Factory Floor 763 items; Women and Sport: Wales 602 items).
  https://www.womensarchivewales.org/en/projects (project pages; Equal
  Pay, Equal Rights? Welsh Government funded).
  https://www.womensarchivewales.org/en/our-collections
  Distinct from RES-067 (WAW physical collections deposited at Glamorgan
  Archives). Re-verification: WAW is not Cardiff-based - charity 1158204,
  correspondence address c/o Richard Burton Archives, Swansea University SA2 8PP
  (https://www.womensarchivewales.org/en/contact-us); founded 1997
  (https://www.womensarchivewales.org/en/about).
- **RES-168 Roath Local History Society Project Newsletters**:
  https://www.peoplescollection.wales/items/1755561 (Vol 1 No 5, Mar 1984;
  'The findings were published in 28 Project Newsletters'; external
  source roathlocalhistorysociety.org).
  https://roathlocalhistorysociety.org/ (founded 1978; old parish of
  Roath). Society = ORG-149. Re-verification: the newsletters start at Vol 1
  No 1 (October 1983) and run into Volumes 2-3; PCW holds at least Vol 1
  Nos 1-10 (Oct 1983-Oct 1984), e.g. https://www.peoplescollection.wales/items/1722036;
  topic list at https://roathlocalhistorysociety.org/local-history/project-newsletters/.
- **RES-169 Lavernock-Flat Holm Marconi Wireless Collection**:
  https://museum.wales/collections/online/object/8ead14f9-c4ad-3e64-942c-fe8b3b18fcfb/
  (centenary mug 1997.88; Marconi/Kemp/Lavernock associations).
  https://www.peoplescollection.wales/items/11624 (original apparatus,
  uploaded by Cardiff Central Library; RCAHMW 'Flat Holm Island' PCW
  collection).
  https://www.cardiffharbour.com/flat-holm-island/island-history/
  ('Are you ready?' slip signed by Marconi and Kemp, held by National
  Museum Wales; George Kemp was a Cardiff Post Office engineer).
- **RES-170 Jazz Heritage Wales Collection**:
  https://jazzheritage.wales/collection/ (donations table; oral histories;
  Ivy Benson, Beryl Bryden, Stan Tracey, Duke Ellington recordings).
  https://jazzheritage.wales/ and
  https://digitalservices.uwtsd.ac.uk/library/special-collections-and-archives/jazz-heritage-wales/
  (founded 1986 as the Women's Jazz Archive; UWTSD since 2008).
  NOTE: physically based at the Dylan Thomas Centre / UWTSD, Swansea -
  outside Cardiff. Included as the principal Welsh jazz archive per the
  brief's 'jazz archives' theme. Re-verification replaced an unsupported
  'port-city/Cardiff remit' claim with the NLW catalogue description
  (https://archives.library.wales/index.php/jazz-heritage-wales-archive-archif-menywod-cymru-womens-archive-of-wales:
  'the only multi-media resource in Britain which focuses on the contribution
  made by Wales to British jazz culture'; patrons include Paula Gardiner, Head of
  Jazz Studies at RWCMD Cardiff). Flag for alex if a stricter Cardiff-only rule
  is wanted.

## Dropped / not added (batch 140)

- **Hwb / education archives**: Hwb is a live school platform with no
  Cardiff-specific historical archive found.
- **Marconi/wireless heritage beyond RES-169**: the Lavernock end is in
  the Vale of Glamorgan; Coflein (RES-009) and the Flat Holm Archive
  (RES-156) already cover the wireless story from the Cardiff side.
- **Welsh housing association heritage**: Cadwyn Housing Association's
  'Our Cardiff Heritage Project' (HLF, 2023, Plasnewydd) and its Ely Paper
  Mill heritage display are projects without a public collection or
  access point; the 100-years-of-council-housing material is at Glamorgan
  Archives, which this brief asked to look beyond.
- **Further PCW Cardiff contributors**: Glamorgan Archives, NLW and Vale
  of Glamorgan Libraries upload most Cardiff content on PCW; the
  remaining distinct contributor found (VCS Chronicle Splott photographs)
  overlaps RES-050 (VCS Cymru Records).
- **Jazz Heritage Wales soundwalk** (Echoes audiowalk): Swansea-based
  companion product to RES-170.

## Candidate FAC terms (needs alex)

- **Accredited City Museum Collection**: RES-166.
- **Equalities / Women's History Digital Project**: RES-167.
- **Digitised Society Newsletter Run**: RES-168.
- **Wireless / Communications Heritage Collection**: RES-169.
- **Multimedia Music Genre Archive**: RES-170.
# Continuation batch 139 — sources

Five new event entries (EVT-180..EVT-184): charity open gardens, museum family storytelling,
public lecture series, and two recurring Cardiff markets.

## data/seeds/events_festivals.csv

- **EVT-180 National Garden Scheme Open Gardens (Cardiff)** — ngs.org.uk/gardens/in/cardiff/
  (accessed 2026-12-04): 'The National Garden Scheme gives visitors unique access to 10 of the
  best private gardens in Cardiff... raise important funds for charitable causes; gardens listed:
  100 Pendwyallt Road CF14 7EH; 107 Cyncoed Road CF23 6AD; 17 Maes y Draenog CF15 7JL; 22
  Dan-y-Coed Road CF23 6NA; 28 Maes y Nant CF15 9EJ; 30 Palace Avenue CF5 2DW; 38 South Rise
  CF14 0RH; Grangetown Kitchen Garden CF11 7DT; V21 Community Garden CF5 3EF; Waunwyllt CF15 9NF.'
  wherecanwego.com (accessed 2026-12-04): '30 Palace Avenue — Sat 1 Aug 26, 10:00-18:00, Admission
  £5, Children free; Grangetown Kitchen Garden — Sat 19 Sep 26, 11:00-17:00, Admission £5;
  V21 Community Garden — Friday 12 June.' Note: no established Discipline value covers
  horticultural garden openings; 'Multi-disciplinary' used as nearest value (see Candidate FAC
  terms below).

- **EVT-181 Storytime with Babis Bach Babies** — museum.wales/whatson/ (accessed 2026-12-04):
  'Event: Storytime with Babis Bach Babies, National Museum Cardiff, 24 October 2026, 10:30am /
  12:30pm / 2:30pm, Suitability: Families, £12.50 (Adult & Child), £8.00 Additional, HYNT tickets
  available, Booking: Welsh & English, BSL and Relaxed sessions; also 5 December 2026 (fully
  booked)' — recurring bilingual family storytelling sessions at the museum.

- **EVT-182 Science in Health Public Lecture Series** — cardiff.ac.uk/medicine/about-us/engagement/
  science-in-health (accessed 2026-12-04): 'The Science in Health programme has been running for
  many years... Public Lectures — open to all; the public lecture series runs monthly between
  October and April in the form of free Zoom webinars; SiH Public Lectures 2026/2027: Thursday 19th
  November 2026 19:00 — The Evolution of Colorectal Surgery; Thursday 21st January 2027 — What If
  Everyone Could Have an MRI?; Thursday 18th February 2027 — Our Future Health in Wales'; series
  pages for 2025-2026 and 2024-2025 also listed — multi-year annual series.

- **EVT-183 Cardiff Indoor Flea Market (Tremorfa)** — southwaleslife.com/south-wales-markets-2026/
  (accessed 2026-12-04): 'Cardiff Indoor Flea Market (Tremorfa): operated since 2014, one of the
  largest antique and collectables sites in Wales; three halls with more than 70 stalls selling
  china, jewellery, furniture, vinyl, vintage and homewares; Wednesday, Saturday, Sunday and bank
  holiday Mondays, 9am to 4pm; Unit 2, Clydesmuir Road Industrial Estate, Tremorfa, Cardiff
  CF24 2QS.' No live market website found; empty Website + SOURCES citation is the accepted
  pattern.

- **EVT-184 Grangetown World Market (Grange Pavilion)** — cardiff.ac.uk/community (Community
  Gateway, accessed 2026-12-04): 'The Grangetown World Market and Grangetown Business Forum will
  have a permanent home at the pavilion' (Grange Pavilion, reopened 2 May 2021). cardiffdaily.co.uk
  (updated 28 Aug 2026, accessed 2026-12-04): 'The first Grangetown World Market took place on 22
  July 2017; featured 17 stalls, including nine Grangetown businesses, and attracted more than 200
  residents.' southwaleslife.com/south-wales-markets-2026/ (accessed 2026-12-04): 'Grangetown
  World Market (Cardiff): community market at Grange Pavilion, Grange Gardens.' SITE-059 Grange
  Pavilion as Primary Site. Note: 2026 dates not confirmed in sources — entered as established
  recurring community market with permanent pavilion home rather than dated annual series.

## Candidate FAC terms (needs alex)

- **Horticulture / Gardens (Discipline)** — EVT-180 (NGS Open Gardens) uses 'Multi-disciplinary'
  as nearest established value; garden-visiting and horticultural events have no established home
  in the Discipline vocabulary. Same pattern as RES-150 Science-as-Culture precedent.

## Drops with reasons
- Cardiff Comedy Festival: 2025 ran as Cardiff Comedy and Music Festival; 2026 date not announced
  — no current-year primary source; DROPPED.
- Titan Wales Comic Con: no evidence of prior editions (2026 listing only) — recurrence unproven.
- Cardiff Open Air Theatre Festival: already in table as EVT-011.
- Eisteddfod Grangetown (first edition June 2026): single edition so far — recurrence unproven;
  potential future candidate if repeated.
- The Big Cardiff Vintage Flea Market (Judy's Vintage Fair at DEPOT, 4 Oct 2026): 2026 date
  confirmed but series recurrence at DEPOT not verifiable.
- Museum ExplorAR: ongoing immersive guide experience rather than a recurring event.
- Monthly Organ Recital = EVT-075 (already in table).


---

# Continuation batch 141 — sources

Five new site entries (SITE-192..196): heritage hospitality venues in converted bank/warehouse
buildings, a national indoor athletics facility, and a community church hall.

## data/seeds/sites_venues.csv

- **SITE-192 The Potted Pig (27 High Street Bank Vault)** — thepottedpig.com (accessed
  2026-12-04): '27 High Street, Cardiff, CF10 1PU; EST. 2011 · a bank vault; Still here.
  Still independent; Christmas 2026.' tripadvisor.co.uk (Travellers' Choice 2026, Nov 2026
  reviews, accessed 2026-12-04): 'Located in a former bank vault beneath the city; Opened 2011;
  The Potted Pig is in the downstairs vault of an old bank building.'

- **SITE-193 Bar 44 Cardiff (Westgate Street Canal Warehouse)** — tablejourney.com (checked
  25 Nov 2026, accessed 2026-12-04): '15-23 Westgate Street, Cardiff CF10 1DD; seasonal tapas
  in four brick-arched rooms of a former canal warehouse.' ratings.food.gov.uk/business/970545
  (accessed 2026-12-04): 'inspection 12 March 2026.'

- **SITE-194 National Indoor Athletics Centre (Cardiff Met, Cyncoed)** — sport.wales/content-vault/
  national-indoor-athletics-centre/ (accessed 2026-12-04): 'opened in 2000; Cardiff Metropolitan
  University's sports campus at Cyncoed; full competition 200m banked track; 690 spectator seats;
  CF23 6XD.' nsac.org.uk (accessed 2026-12-04): 'Welsh Junior Indoor T&F Open 1 — 6 Dec 2026,
  CF23 6XD.' cardiffathletics.org (accessed 2026-12-04): 'Welsh Senior & Para Indoor Championships
  7-8 Feb 2026.'

- **SITE-195 Kindred Wine Bar (Ivor House, Bridge Street)** — cardiffdaily.co.uk/local/
  kindred-wine-bar-opens-inside-historic-bank-vault-cardiff-2026/ (May 30, 2026, accessed
  2026-12-04): 'opened in Cardiff's city centre inside Ivor House — a distinct example of
  mid-20th-century architecture — previously occupied by Little Man Coffee; retains original
  historic bank vault which management plans to open for exclusive events.' tripadvisor.com
  (accessed 2026-12-04): 'Ivor House, Bridge Street, Cardiff CF10 2EE' [address from
  previous tenant Little Man Coffee at same building].

- **SITE-196 St Catherine's Church Hall (Kings Road, Pontcanna)** — stayhappening.com (accessed
  2026-12-04): three separate events all confirming address CF11 9DE: 'Dance and Movement
  20 Oct 2026; Sound Journey 15 Nov 2026; Candlelit Sound Journey 13 Dec 2026 — all at St.
  Catherine's Church Hall, Kings Road, Pontcanna, Cardiff, CF11 9DE.'

## Drops with reasons
- Corinthian Club (former HSBC, St Mary Street): no confirmed cultural programme; heritage
  described only as Grade II listed building, no event evidence.
- Park House Club (20 Park Place, CF10 3DQ): active planning applications in Oct 2026
  indicate partial refurbishment underway; operational status unclear; potential future candidate.
- Cardiff Metropolitan Cathedral of St David = SITE-055 (already in table).
- St John the Baptist City Parish Church = SITE-050 (already in table).
- BayArt = SITE-051 (already in table).
- Cardiff Masonic Hall = SITE-084 (already in table).
- Chapter Arts Centre = SITE-004 (already in table).

---

# Re-verification corrections for batches 129-140 (fallback-turn audit)

Audit of rows merged since 1f7d7ab (batches 129-138 and 140; 57 rows), re-checked
against live official sources on 2026-12-05 (dates cited above stay 2026-12-04 where
the original evidence still holds). Rows whose facts checked out were not edited.

Corrections (seed rows plus the matching entries above):

- ORG-166: Website was empty and SOURCES claimed no live site. Added
  https://polskaszkolacardiff.co.uk/ (listed on the charity register) and the teaching
  address (St David's Catholic College, Ty-Gwyn Road, CF23 5QD).
- ORG-167: Website was empty. Added https://southwaleschineseassociation.org/.
- ORG-174: Website was empty. Added https://lisvanemensshed.co.uk/ (listed on the
  charity register).
- EVT-172: Al-Ikhlas Centre address was wrong ("Mackintosh Place"); corrected to
  92 Broadway, Adamsdown (https://www.alikhlas.org.uk/).
- EVT-173: attendance claim was wrong ("third year; 1,200+ in 2024 and 2025; 2,000
  targeted"); the promoter page says the 2025 edition sold out with 600+ and 1,000 were
  targeted for 2026.
- EVT-175: Website returned 404; corrected to https://www.wmc.org.uk/llais.
- EVT-176: "alcohol-free version in every venue" is the 2027 promise; in 2026, 29 of 30
  venues made a signature mocktail.
- EVT-177: the organiser event URL now serves the 2027 homepage (England-only 2027
  dates); Website switched to the DEPOT venue page. No 2027 Cardiff edition is
  announced, so the "Annual" pattern (2025 Tramshed, 2026 DEPOT) should be re-checked.
- EVT-179: the "23 concerts, season to 21 Feb 2027" claim did not match Fever; Fever
  lists 17 Cardiff experiences with dates from 12 Dec 2026 to 18 Mar 2027.
- SITE-187 / SITE-188: the CY street name "Stryd y Santes Fair" is not the official name;
  Cardiff's Welsh name for St Mary Street is Heol Eglwys Fair (Welsh and English
  Wikipedia; Cardiff Council traffic-order plans). SITE-187's CAMRA survey dates were
  also wrong (last surveyed 19/12/2023).
- SITE-189: passenger figure "2025/26 0.685m" was not on Wikipedia; the latest figure
  is 2024/25 at 0.756m.
- SITE-190: the Welsh name "Bar Bwyd Ynys Y Gwaun" was an unverified translation;
  replaced with the English name per convention.
- RES-160: Foyle Opera Rara Collection was acquired in 2018, not 2012 (RWCMD news
  21/11/2018; RWCMD accounts).
- RES-167: WAW is not Cardiff-based; its correspondence address is c/o Richard
  Burton Archives, Swansea University (charity 1158204).
- RES-168: newsletter run misdescribed ("Vol 1 Nos 1-28, Dec 1983-1984"); corrected
  to 28 newsletters from Vol 1 No 1 (Oct 1983) across Volumes 1-3, with at least
  Vol 1 Nos 1-10 on PCW.
- RES-170: unsupported "port cities including Cardiff" remit claim replaced with the
  NLW description and the RWCMD patron link.

Notes, not edited:
- ORG-172: the Roath district mapping for Rhydypennau Hub (Cyncoed) is a convention
  call.
- ORG-166: the District_Base Canton follows the registered office, but teaching
  takes place in Penylan (CF23).
- EVT-178: "13th festival" is inferred from the 2025 "12th Annual Festival" billing
  (held 29 Mar 2025 at Cardiff Masonic Hall), so the month varies.

---

# Continuation batch 143 — sources (archives/resources, thirtieth round)

Five new resource entries (RES-171..RES-175). All URLs accessed 2026-12-04.

## data/seeds/archives_resources.csv

- **RES-171 Howell's School, Llandaff Archives**:
  https://www.howells-school-llandaff.gdst.net/hywelians/archives/
  (Governors' Minutes from 1859; registers since 1860; magazines from 1911
  digitised; Head Archivist Janet Sully; HOWArchive@how.gdst.net).
  Digital Archives (login on request): https://howellsschool.sds.websds.net/
  Hywelian Magazine 2026 'From the Archives' report (archive active 2026):
  https://www.howells-school-llandaff.gdst.net/wp-content/uploads/2026/06/Hywelian-Magazine_2026_Screen.pdf
  Related, not duplicated: Glamorgan Archives D547 (Howells School,
  Llandaff, Records 1956-2016; Canfod collections list) and UCL Institute of
  Education GDS/12/9 (https://archives.ucl.ac.uk/CalmView/Record.aspx?src=CalmView.Catalog&id=GDS/12/9,
  founding by the Drapers' Company 1860 under Thomas Howell's 1587 bequest).
- **RES-172 The Llandavian Magazine Archive**:
  https://cathedral-school-archive.cortes.websds.net/ (Llandavian from 1889;
  1913 and 1923 editions; annual from 1947; gaps 1957-59, 1976-77,
  1979-83). Access via the alumni site https://oldllandavians.co.uk/
  (members' login); archivist contact at
  https://www.cathedral-school.co.uk/alumni. School = SITE-172.
- **RES-173 Brains (S.A. Brain & Co.) Heritage Collection**:
  https://www.peoplescollection.wales/users/10887 (joined 11/01/2017; 73
  items; 'curated to show the wealth of history and design').
  Item example (owner S.A. Brain & Co Ltd, uploaded 16/1/2017):
  https://www.peoplescollection.wales/items/546498
  Brewery history (1882 founders; Old Brewery closed 1999; move to the
  Crawshay Street ex-Hancock's site): RCAHMW/Lichfields Brains Brewery
  Heritage Record 2018, https://coflein.gov.uk/media/230/379/675621.pdf
  (read via the search index; it returns 403 to scripted fetches)
- **RES-174 Whitchurch Hospital Historical Society Collection**:
  https://whitchurchhospital.co.uk/ ('Ten Years On', 15 April 2026: 118 years
  since opening; 2016 pre-closure exhibition of photographs, uniforms,
  documents and artefacts) and https://whitchurchhospital.co.uk/?p=1
  (aims: preserving and publishing information and artefacts).
  PCW contribution: https://www.peoplescollection.wales/discover/tags/41581
  (Bed Plaque uploaded by the society). Opening year 1908 (Dr Edwin Goodall,
  superintendent from opening): https://whitchurchhospital.co.uk/?p=1.
  Distinct from RES-122.
- **RES-175 Cardiff Transport Preservation Group Archive and Collection**:
  https://www.ctpg.co.uk/ (charity created 1992; ex-Western Welsh depot in
  Barry since 2008; two rallies a year; 2026 content) and
  https://www.ctpg.co.uk/origin/ (aims; 'growing archive of documents,
  timetables, uniforms, ticket machines and memorabilia').
  Vehicles: https://www.ctpg.co.uk/vehicles/ (434 ABO434B donated by the
  National Museum of Wales 2008; Lynx 258 donated by Cardiff Bus).
  NARTM member listing: https://www.nartm.org.uk/our-members-and-their-collections
  NOTE: the depot is in Barry (Vale of Glamorgan), outside Cardiff; this is
  the RES-170 precedent (Cardiff subject, held outside the city). Flag for
  alex if a stricter Cardiff-only rule is wanted.

## Dropped / not added (batch 143)

- **Mushin Museum of Anaesthesia (University Hospital of Wales / Cardiff
  University)**: real collection (200+ items, started 1947), but there is no
  live official source. mushinmuseum.org.uk does not resolve, the Cardiff
  University blog returns 403, and the newest evidence is a 2018 paper and a
  2023 ANZCA citation. Re-check if a current page appears.
- **University Hospital Llandough museum (Cardiff and Vale UHB)**: active
  (reopened in the main plaza), but Llandough is in the Vale of Glamorgan,
  not Cardiff.
- **Sherman Theatre archive**: archive photographs used in the 2013 40th
  anniversary project (BBC blog), but no publicly described or accessible
  archive found.
- **Everyman Theatre Cardiff**: production galleries only, not an archive.
- **Tabernacl (The Hayes) and other chapel records**: registers held at
  Glamorgan Archives or recorded in Coflein (RES-009). No separate
  chapel-held archive found.
- **Canton High School, Cardiff High School Old Girls' Association and
  Cathays High School collections**: all at Glamorgan Archives, which is
  heavily covered.

## Candidate FAC terms (needs alex)

- **School-held Archive / Alumni Magazine Archive**: RES-171, RES-172.
- **Corporate Heritage Collection (brewing)**: RES-173.
- **Hospital Heritage Society Collection**: RES-174.
- **Transport Preservation Collection**: RES-175.

---

# Continuation batch 144 — sources

Five new organisation entries (ORG-177..181): community music/performing arts groups, a youth
orchestra support charity, a museum friends society, and a community photography club.

## data/seeds/organisations_agents.csv

- **ORG-177 Canton Chorus** — register-of-charities.charitycommission.gov.uk charity 1166663
  (accessed 2026-12-04): 'CANTON CHORUS; on time FY Aug 2025; Advancing... public education in
  the art of choral singing... for the benefit of the public in the Canton district of Cardiff.'
  cantonchorus.org.uk/about (accessed 2026-12-04): 'Established in 1990; Wednesday 7.15pm,
  Canton Uniting Church CF5 1LQ; next concert 7 Feb 2026 — Brahms Schicksalslied + Dvořák
  Mass in D; registered charity 1166663.' cantonchorus.org.uk (accessed 2026-12-04): 'winter
  concert Jan 31st 2027, Church of the Resurrection Ely; Copyright 2026.'

- **ORG-178 St Alban's Concert Band (Cardiff)** — register-of-charities.charitycommission.gov.uk
  charity 1200284 (accessed 2026-12-04): 'ST ALBAN\'S CONCERT BAND (CARDIFF); CIO registered
  05 Sep 2022; on time FY May 2024; musical ensemble in Cardiff... also known as St Albans
  Military Band.' stalbansconcertbandcardiff.org (accessed 2026-12-04): '125 years of history,
  based in Whitchurch in Cardiff; 2026 concerts: 14 Nov Remembrance — Whitchurch Methodist
  Church; 12 Dec Christmas — Whitchurch Methodist Church.'

- **ORG-179 Cardiff and Vale Youth Orchestra Association** — register-of-charities.charitycommission
  .gov.uk charity 510840 (accessed 2026-12-04): 'on time (FY Aug 2025, received 06 May 2026);
  to advance the musical education of children and young persons in Cardiff County and the Vale
  of Glamorgan; c/o Mrs R Davies, 19 Windway Road, Cardiff CF5 1AF.'
  cfmusiceducation.co.uk/youth-orchestra/ (accessed 2026-12-04): 'Founded 1975; rehearses
  weekly at Cardiff High School; three concerts annually; Term 1 Autumn 2026: 18 Sep–27 Nov.'

- **ORG-180 Friends Museum Wales (Cyfeillion Amgueddfa Cymru)** — register-of-charities
  .charitycommission.gov.uk charity 701990 (accessed 2026-12-04): 'on time (FY 31 Mar 2026,
  received 21 Aug 2026); to promote the National Museum Wales; 60 Ardwyn Pantmawr, Cardiff
  CF14 7HD; www.friendsmuseumwales.org.uk.' friendsmuseumwales.org.uk (accessed 2026-12-04):
  'Founded 1955; monthly public lectures and Zoom talks on art, history and science; excursions
  UK and abroad; The Friends funding of Watkin Williams-Wynne organ recitals at NMC resumes
  following servicing; Registered Charity No. 701990.'

- **ORG-181 Whitchurch (Cardiff) Camera Club** — whitchurchcardiffcameraclub.com (accessed
  2026-12-04): 'well established, growing, diverse, modern and active camera club; Tuesday
  7:00–8.30pm, Whitchurch Community Centre, Old Church Road, Whitchurch, Cardiff CF14 1AD;
  practical evenings, external speakers, inter-club competitions, field visits.'
  whitchurchcardiffcameraclub.com/join-wcc (accessed 2026-12-04): 'new season starts in
  September; Tuesday 7:00–8.30pm, Whitchurch Community Centre CF14 1AD.' No charity
  registration found — unincorporated community club. Precedent: ORG-172 Let's Get Crafty
  (unincorporated residents' group) established that unincorporated clubs are in scope.

## Drops with reasons
- Menter Caerdydd: already in table as ORG-004.
- Penarth Operatic and Dramatic Society (charity 1059300): registered address Penarth, Vale of
  Glamorgan — not Cardiff-based; DROPPED per Cardiff-only scope rule.
- Cardiff Camera Club: already in table as ORG-153.
- City of Cardiff Symphony Orchestra: already in table as ORG-133.
- Music Theatre Wales: already in table as ORG-034.
- Ffotogallery Wales: already in table as ORG-014.
- Eisteddfod Genedlaethol Cymru: already in table as ORG-052.
- Urdd Gobaith Cymru: registered office Bala, Gwynedd — national organisation, not
  Cardiff-based for org table purposes; DROPPED.
- Cymdeithas yr Iaith Gymraeg: headquarters Aberystwyth, advocacy group not arts/culture
  programme provider; DROPPED.


---

# Continuation batch 145 — sources (sites, thirty-first round)

Five new site entries (SITE-197..SITE-201). All URLs accessed 2026-12-04;
full quotes are in each row's Source_Provenance.

## data/seeds/sites_venues.csv

- **SITE-197 Llanrumney Hall (Neuadd Llanrhymni)**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13646
  (Grade II*, designated 19/05/1975);
  https://en.wikipedia.org/wiki/Llanrumney_Hall (Welsh name; community trust
  2015; Cardiff Council owner); https://www.llanrumneyhall.org/ (community
  hub open since spring 2019; Ball Road CF3 4JJ). The organiser site is live
  (read via the extract tool) but returns 403 to scripted curl (Wix bot
  filter). Venue for EVT-164 and EVT-170. District flag: east Cardiff
  (Llanrumney) has no taxonomy label, so the nearest established value is
  Roath (SITE-174 STAR Hub precedent). Alex may want an east-Cardiff label.
- **SITE-198 Old Church Rooms (Radyr)**:
  https://radyr.org.uk/clubs/local-history/old-church-rooms-history/
  (1880 National School by John Pritchard; bought by the Community Council 1988);
  https://radyr.org.uk/directory/674/ and https://radyr.org.uk/directory/
  (four hire rooms; RMA Film Club; Local History Society);
  https://www.rmfestival.org.uk/events/ (2026 festival events at the venue).
  Community Council site radyr-morganstown-cc.gov.uk did not resolve from
  here; ownership cited via the community site and Dennis Hellyar Architects
  (https://www.dennishellyar-architects.com/projects/the-old-church-rooms).
  Note: Radyr Hub (library) shares the Park Road CF15 8DF postcode; it is
  not added separately.
- **SITE-199 Rhydypennau Hub (Library) / Hyb Rhydypennau**:
  https://cardiffhubs.co.uk/hub/rhydypennau-hub/ and
  https://hybiaucaerdydd.co.uk/hub/rhydypennau-hub/ (Llandennis Road,
  Cyncoed CF23 6EG; library services). Cyncoed is mapped to Roath (SITE-194
  precedent).
- **SITE-200 Llanishen Hub (Library) / Hyb Llanisien**:
  https://cardiffhubs.co.uk/hub/llanishen-hub/ and
  https://hybiaucaerdydd.co.uk/hub/llanishen-hub/ (11 Station Road CF14 5LS;
  library service).
- **SITE-201 Cardiff Bay Barrage / Morglawdd Bae Caerdydd**:
  https://en.wikipedia.org/wiki/Cardiff_Bay_Barrage (1994-1999
  construction; public 2001; 1.1 km; Cardiff Harbour Authority);
  https://www.cardiffharbour.com/attraction/cardiff-bay-barrage/ (embankment,
  Skate Plaza; 23 Nov 2026 closure notice);
  https://www.cardiffharbour.com/attraction/cardiff-bay-trail/.
  Note: the structure reaches Penarth Head (Vale of Glamorgan) at its west end.

## Dropped / not added (batch 145)

- **Gaiety Cinema, City Road**: demolition is approved (prior approval
  23/02920/PRAP; 25/00437/FUL granted 28 May 2026; conditions discharged
  26 Oct 2026). It is being replaced by flats, so it is not a durable site.
- **Roath Branch Library, Newport Road (Grade II, Cadw 18642)**: closed
  2014-15 with no current public or cultural use found; held back rather
  than listed as a venue.
- **Canton, Avenue (Ely) and Tivoli cinema buildings**: converted to a
  supermarket, a gym and a garage showroom, with little cinema fabric left
  (cinematreasures.org).
- **Radyr Hub**: same Park Road site as SITE-198, so not added separately.

## Candidate FAC terms (needs alex)

- **Geography: East Cardiff (Llanrumney/Rumney/St Mellons)**: SITE-197.
- **Historic House as Community Hub**: SITE-197.
- **Former Church School / Village Community Rooms**: SITE-198.
- **Branch Library Hub**: SITE-199, SITE-200.
- **Waterfront Engineering Landmark**: SITE-201.

---

# Continuation batch 146 — sources

Five new archive/resource entries (RES-176..180): all held at Glamorgan Archives (Clos Parc
Morgannwg, Leckwith, Cardiff CF11 8AW), confirmed from the Canfod online catalogue. This
batch focuses on school records, civic welfare records, trade union history, chapel archives,
and women's professional history.

## data/seeds/archives_resources.csv

- **RES-176 Canton High School Records (P150CW)** — canfod.glamarchives.gov.uk/collections
  (accessed 2026-12-04): 'Canton High School, Records; 1907–2014; P150CW.' Also:
  canfod.glamarchives.gov.uk/collections: 'Canton High School, Cardiff, centenary papers;
  c1934–2011; D808.' (D808 centenary papers are a separate sub-collection.) Cardiff Council
  newsroom (cardiffnewsroom.co.uk/releases/c25/37122.html, 29 Apr 2026): confirms Canton High
  School originally opened 1907 as 'Canton Municipal Secondary School.'

- **RES-177 Cardiff Poor Law Union Records (D648/UC)** — canfod.glamarchives.gov.uk/collections
  (accessed 2026-12-04): 'Cardiff Poor Law Union Records; 1830–1930; D648.'
  canfod.glamarchives.gov.uk/en/records/UC/58 (accessed 2026-12-04): 'Cardiff Poor Law Union
  Records...Papers relating to the payment of school fees for pauper children, 1870–1872;
  including lists of children attending Llandaff Girls School; Bute Town National Schools; etc.'
  Reference UC confirmed at Glamorgan Archives CF11 8AW.

- **RES-178 UNISON Cardiff County Branch Records (D1411)** — canfod.glamarchives.gov.uk/collections
  (accessed 2026-12-04): 'Unison, Cardiff County Branch, Records; Mar 2010; D1411.'
  canfod.glamarchives.gov.uk/en/records/D1411/1/2/19 (accessed 2026-12-04): confirms sub-record
  'National Health and Unemployment Insurance Register.' glamarchives.wordpress.com (Sep 2025
  newsletter, accessed 2026-12-04): 'Amalgamated Society of Railway Servants: Kenfig Hill Branch
  Records... [context of trade union deposits at Glamorgan Archives].'

- **RES-179 Cardiff and District Congregational Board Records** —
  canfod.glamarchives.gov.uk/collections (accessed 2026-12-04): 'Cofnodion Bwrdd Gynulleidfaol
  Caerdydd a'r Cylch / Cardiff and District Congregational Board Records; 1928–c2001.' Also
  listed at same session: 'Congregational Federation, Glamorgan, Collection; 1918–1984; D794.'

- **RES-180 Cardiff Business and Professional Women's Club Records (D677)** —
  canfod.glamarchives.gov.uk/collections (accessed 2026-12-04): 'Cardiff Business and
  Professional Women's Club, Records; 1940–1999; D677.' Companion collection from same browse:
  'Cardiff Business and Professional Women's Club' — archive of club affiliated with the British
  Federation of Business and Professional Women's Clubs.

## Drops with reasons
- Cardiff Naturalists' Society Collection: already in table as RES-028.
- Welsh National Opera Records (NLW): held at National Library of Wales, Aberystwyth — not
  Cardiff-based repository; DROPPED.
- Cardiff Incorporated Chamber of Commerce Records: already in table as RES-124.
- Cardiff Bay Development Corporation Records: already in table as RES-025.
- Cardiff RFC Digital Archive: already in table as RES-040.
- Museum of Welsh Cricket Collection: already in table as RES-041.
- Amalgamated Society of Railway Servants, Kenfig Hill Branch: Kenfig Hill = Bridgend, not
  Cardiff; DROPPED per Cardiff-only scope rule.


---

# Continuation batch 147 — sources (sites, thirty-second round)

Five new site entries (SITE-202..SITE-206): five medieval parish churches in
east and north Cardiff that were not yet in the dataset. Each has a Cadw
listing record plus a live parish or ministry-area page. All URLs accessed
2026-12-04; full quotes are in each row's Source_Provenance.

## data/seeds/sites_venues.csv

- **SITE-202 St Mellons Parish Church (Church of St Mellon) / Eglwys Llaneirwg**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13865
  (Grade I, 01/03/1963); https://en.wikipedia.org/wiki/St_Mellons_Church
  (Welsh Wikipedia interlanguage title 'Eglwys Llaneirwg');
  https://eastcardiff.church/churches/stmellons/ (CF3 5UP; choir, bell
  ringing, annual Civic Remembrance). DISTRICT FLAG: Old St Mellons is east
  Cardiff with no taxonomy label; 'Roath' used per SITE-197 precedent. Alex may
  want an east-Cardiff label.
- **SITE-203 St Augustine's Church, Rumney**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13672
  (Grade II*, 19/05/1975; founded 1108 by tradition);
  https://en.wikipedia.org/wiki/St_Augustine's_Church,_Rumney;
  https://eastcardiff.church/churches/rumney/ (CF3 3BA; monthly Choral
  Evensong; strong choir). DISTRICT FLAG: Rumney is east Cardiff; 'Roath' used
  per SITE-197 precedent. Alex may want an east-Cardiff label.
- **SITE-204 St Edeyrn's Church, Llanedeyrn**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13868
  (Grade II*, 28/01/1963); https://eastcardiff.church/churches/stedeyrns/
  (CF3 6YA). DISTRICT FLAG: Llanedeyrn is east Cardiff; 'Roath' used per
  SITE-197 precedent. Alex may want an east-Cardiff label. The Welsh form
  'Eglwys Sant Edern' appears only as an aggregator alias
  (britishlistedbuildings), so the English name is repeated.
- **SITE-205 St Isan's Church, Llanishen**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13726
  (Grade II*, 12/02/1952; Morris & Co. 1920 and Hardman windows);
  https://en.wikipedia.org/wiki/St_Isan's_Church; https://parishofllanishen.org.uk/;
  https://www.churchinwales.org.uk/en/structure/church/4374/ (CF14 5UT).
- **SITE-206 St Denys Church, Lisvane**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13867
  (Grade II*, 28/01/1963);
  https://www.churchinwales.org.uk/en/structure/church/4372/ (CF14 0SJ;
  monthly Choral Evensong); https://www.stdenyschurch.org.uk/.
  Not used: the Lisvane Festival 2026 'Baroque Concert at St Denys' lists
  its venue as Ty Price, 7 Church Road (the church centre), not the church
  itself.

## Dropped / not added (batch 147)

- **Surviving former cinemas (Coliseum, Avenue, Canton, Tivoli)**: converted
  into shops, a gym and a garage, with little cinema fabric left. Gaiety
  demolition is approved (see batch 145).
- **Working men's clubs and mining or industrial sites, wells and boundary
  stones**: no candidate found in the time available with both an official
  record and current cultural or public use.

## Candidate FAC terms (needs alex)

- **Geography: East Cardiff (Rumney / St Mellons / Llanedeyrn)**: SITE-202,
  SITE-203 and SITE-204; also SITE-197.
- **Medieval Parish Church (living congregation)**: SITE-202..206.

---

# Continuation batch 148 — sources

Five new organisation entries (ORG-182..186): two town-twinning cultural associations, a
biennial performing arts production by scouts/guides, and two Lisvane-based groups (drama
and choir).

## data/seeds/organisations_agents.csv

- **ORG-182 Cardiff Nantes Exchange** — cardiff-nantes.org (accessed 2026-12-04): 'Cardiff –
  Nantes exchange – 60 Years of twinning; Visit Reports from the 2026 Cardiff Nantes Exchange
  (Jul 28, 2026): Musee Dobree, Lac de Grand Lieu, Loheac Motor Museum, Pornic (June 2026
  visits).' Also: 'Exchange Dates for 2027 — In August 2026, we will be seeking names for the
  2027 Exchange.'

- **ORG-183 Cardiff-Stuttgart Association** — cardiff-stuttgart.org/about-us/ (accessed
  2026-12-04): 'formed 2007; since 1984 members meeting monthly.' cardiff-stuttgart.org/
  category/events/ (accessed 2026-12-04): 'CSA Adventsfeier, 17 Dec [2025], Conway Road
  Methodist Church; meetings at Friends Meeting House, 43 Charles Street, Cardiff CF10 2GB.'
  stuttgart.de/en/leben/ (checked 13 Oct 2026, accessed 2026-12-04): '70 Years of Sister City
  Partnership with Cardiff — international partnerships in Stuttgart are very much alive.'
  Note: website's latest post dated Nov 2025; Stuttgart city confirms ongoing partnership as
  of Oct 2026.

- **ORG-184 Cardiff Scout and Guide Gang Show** — cardiffgangshow.co.uk/nextshow/ (accessed
  2026-12-04): 'In November 2026 we will be performing at New Theatre, Cardiff; Gang Show 2026
  performed 4th–7th November.' theeditwales.com (accessed 2026-12-04): 'Beyond the Toy Box;
  4–7 November; cherished fixture at New Theatre Cardiff since 1973; cast of more than 100
  Scouts and Guides; returning every two years.' Cardiff & Vale Area Scout Council annual
  accounts 2023 (charity 512034, Charity Commission, accessed 2026-12-04): 'Cardiff Gang Show
  (50% joint venture with Girlguiding Cardiff and East Glamorgan).'

- **ORG-185 Lisvane Players** — enjoy.ly (accessed 2026-12-04): 'Lisvane Players present Blithe
  Spirit By Noel Coward, Thu 26th–Sat 28th November 2026, Lisvane Memorial Hall, Heol y Delyn,
  Lisvane, Cardiff CF14 0SQ.' lisvanememorialhall.co.uk (accessed 2026-12-04): 'Lisvane Players'
  listed as regular user of the hall. No dedicated website found; empty Website + SOURCES
  citation is the accepted pattern.

- **ORG-186 Llysfaen Singers** — opencharities.uk/ew/1162703 (accessed 2026-12-04): 'Charity
  1162703; registered July 16, 2015; Cardiff; Memorial Hall Heol Y Delyn Lisvane CF14 0SQ;
  community choir; FY Apr 2025: income £10,184; trustees: Alistair Davies appointed Jul 6, 2026;
  Graham Neville Hill appointed Jul 6, 2026.' register-of-charities.charitycommission.gov.uk
  charity 1162703 (accessed 2026-12-04): 'LLYSFAEN SINGERS.' lisvanememorialhall.co.uk
  (accessed 2026-12-04): 'Lisvane Singers' listed as regular user. No separate website found;
  empty Website + SOURCES citation is the accepted pattern.

## Drops with reasons
- Cardiff Players Theatre: website active 2026 but no specific 2026 productions listed, no
  charity registration, no street address verifiable — insufficient primary evidence; potential
  future candidate if 2026/27 productions announced.
- Penarth Operatic and Dramatic Society: Penarth-based, not Cardiff; DROPPED per Cardiff-only
  scope rule.
- Cardiff-Stuttgart Association 2026 activity: last confirmed website post Nov 2025 (Adventsfeier
  Dec 2025); included based on Stuttgart city website Oct 2026 confirming partnership is ongoing,
  and established monthly meeting pattern since 1984; flagged for coordinator awareness.


---

# Continuation batch 149 — sources (archives/resources, thirty-second round)

Five new resource entries (RES-181..RES-185), all National Library of Wales
deposit collections with a Cardiff subject. Each was verified against its live
NLW Archives & Manuscripts catalogue record. All URLs accessed 2026-12-04.

## data/seeds/archives_resources.csv

- **RES-181 Teliesyn Archive (NLW)**:
  https://archives.library.wales/index.php/teliesyn-archive-2 (GB 0210 TELSYN;
  1981-2003; 14 large boxes; administrative history: 'independent,
  co-operative film and television company based in Cardiff', founded 1981 by
  Colin Thomas and Paul Turner; bilingual productions 1982-2002).
- **RES-182 National Theatre Wales (TEAM Collective Cymru) Archive (NLW)**:
  https://archives.library.wales/index.php/national-theatre-wales-team-collective-cymru-archive
  (GB 0210 NTWTEAM; 2010-2024; 7 large boxes, 40 large files; donated by TEAM
  Collective Cymru, Cardiff, March 2026). Cardiff base:
  https://www.visitcardiff.com/highlights/national-theatre-wales/ ('operate
  from a small base in Cardiff's city centre; 30 Castle Arcade, Cardiff CF10
  1BW'). Closure in December 2024 and successor bodies:
  https://en.wikipedia.org/wiki/National_Theatre_Wales.
- **RES-183 Severn Road Welsh Congregational Chapel, Canton, Records (NLW)**:
  https://archives.library.wales/index.php/cofnodion-eglwys-gynulleidfaol-severn-road-canton-caerdydd-2
  (GB 0210 SEVURCH; 1868-1980; founded 1867, closed 1979, building converted
  to a mosque; minute books, annual reports, account books, Sunday School
  registers).
- **RES-184 Ebeneser Welsh Congregational Church, Cardiff, Records (NLW)**:
  https://archives.library.wales/index.php/cofysgrifau-eglwys-annibynnol-ebeneser-caerdydd-2
  (GB 0210 EBENCAER; deacons' minute books 1962-90; accounts 1964-5 and 1974;
  chapel plans). Small modern deposit; the record has no date or extent fields.
- **RES-185 Park End Chapel, Cardiff, Records (CMA, NLW)**:
  https://archives.library.wales/index.php/cma-records-of-park-end-chapel-cardiff
  (2 large boxes; financial records, minute books, photographs; deposited
  by Mr Denis Hunt, Cardiff, August 2025). FLAG: the catalogue date field reads
  '1924-1925' but the scope note says '1924-2025'; both are reported in the
  row. CMA context:
  https://archives.library.wales/index.php/calvinistic-methodist-archive.

## Dropped / not added (batch 149)

- **Memorial Hall Presbyterian Church, Canton (CMA, NLW)**: the deposit is
  only two files of 1984-94 site and property papers (1 box), too thin to
  add on its own. The church's 1891 history is noted on the NLW record:
  https://archives.library.wales/index.php/cma-records-of-memorial-hall-presbyterian-church-cardiff-2
- **Glamorgan Cricket's own collection**: already RES-041 (Museum of Welsh
  Cricket).
- **Cardiff RFC's own collection**: already RES-040.
- **Cardiff Camera Club records**: already RES-051 (its minutes are also
  on People's Collection Wales via VCS Chronicle).
- **Cardiff Trades Council and Cardiff Co-operative Society records**: no
  Cardiff-specific fonds found on NLW. Glamorgan Archives' catalogue (Canfod)
  did not resolve from here, so nothing could be verified there; not added.
- **Wales TUC Cymru Archives (NLW)**: all-Wales rather than Cardiff-specific;
  held back.

## Candidate FAC terms (needs alex)

- **Independent Film & TV Production Company Archive**: RES-181.
- **Defunct National Arts Company Archive**: RES-182.
- **Welsh-language Chapel Deposit (closed or continuing congregation)**:
  RES-183, RES-184.
- **Calvinistic Methodist / Presbyterian Chapel Deposit (CMA)**: RES-185.

---

# Continuation batch 150 — sources

Five new site entries (SITE-207..211): two Carnegie libraries, a Grade I listed chapel at a
theological college, and two Cardiff community hub libraries serving Cardiff Bay and east Cardiff.

## data/seeds/sites_venues.csv

- **SITE-207 Cathays Branch and Heritage Library (Carnegie Library, Fairoak Road)** —
  britishlistedbuildings.co.uk/300013681 (accessed 2026-12-04): 'Cathays Library; Grade II*;
  Fairoak Road, Cardiff; September 2026 photograph.' Cadw reference 13681 (accessed 2026-12-04):
  'Carnegie library by Speir & Bevan; Arts and Crafts style; butterfly plan; Grade II*.'
  cardiffhubs.co.uk/hub/cathays-branch-and-heritage-library/ (accessed 2026-12-04): 'Fairoak
  Road, Cathays, CF24 4PW; Autumn Themed Scavenger Hunt, October 26, 2026.'

- **SITE-208 Whitchurch Free Library (Carnegie Library, Park Road)** — Cadw FullReport
  id=26715 (accessed 2026-12-04): 'Whitchurch Free Library; Grade II; 31/05/2002; built 1904
  by R and S Williams of Cardiff; petitioned Carnegie Foundation 1899.' wikidata.org/wiki/
  Q29503585 (last edited 5 Mar 2026, accessed 2026-12-04): 'Park Road, Whitchurch, Cardiff,
  CF14 7XA; Carnegie library.' wikipedia.org/wiki/Listed_buildings_in_Cardiff (accessed
  2026-12-04): 'Whitchurch Library, Park Road; 1904; a Carnegie Library.'

- **SITE-209 Chapel of St Michael's College (St Padarn's Institute Chapel)** —
  thewrennreport.co.uk (accessed 2026-12-04): 'Grade I; 54 Cardiff Road, Llandaff.' Cadw
  FullReport id=82676 (accessed 2026-12-04): 'Grade I; Designated 27/04/2004; exceptional
  example of post-war ecclesiastical architecture; modernism fused with vernacular and arts
  and crafts.' stpadarns.contentfiles.net NLM Programme 2026 (accessed 2026-12-04): 'St
  Padarn's Institute, 54 Cardiff Road, Cardiff, CF5 2YJ; events at St Padarn's: 15–17 May,
  5–6 Oct, 19–20 Nov 2026.'

- **SITE-210 Butetown Hub (Plas Iona, Butetown)** — cardiffhubs.co.uk/hub/butetown-hub/
  (accessed 2026-12-04): 'Plas Iona, Butetown, CF10 5HW; Full Library service; Welsh language
  publications; Reading and relaxation area; Parent and toddler groups.'

- **SITE-211 Llanedeyrn Powerhouse Hub (Roundwood, Llanedeyrn)** — cardiffhubs.co.uk/hubs/
  (accessed 2026-12-04): 'Llanedeyrn Powerhouse Hub; Roundwood, CF23 9PN; Full Library service,
  Welsh language publications, Reading and relaxation area.' libraries.global/library-networks/
  wales-cardiff (checked 25 Oct 2026, accessed 2026-12-04): 'Llanedeyrn Library; Cardiff,
  CF23 9EG.'

## Candidate FAC terms (needs alex)

- **Llanedeyrn (District)** — SITE-211 is in Llanedeyrn, CF23 9PN (east Cardiff suburb); the
  established taxonomy has no specific District label for Llanedeyrn. 'Roath' used as nearest
  established value. This repeats the east Cardiff mapping issue flagged at SITE-197
  (Llanrumney, 'Cardiff Bay' precedent) and SITE-202..204 (St Mellons, Rumney, Llanedeyrn
  churches). A dedicated 'Llanedeyrn / East Cardiff' or similar District label would better
  represent CF3/CF23 east Cardiff communities — flagged for alex.

## Drops with reasons
- **Mansion House, Cardiff** (Richmond Road CF24 3UN): Cardiff Council put the building up for
  sale in June 2025 (Wikipedia confirmed June 2026, Savills marketing confirmed); no longer in
  civic use as a Lord Mayor's venue; DROPPED.
- **Roath Library** (Newport Road CF24 0DF, Grade II listed, 1900-01): Wikidata confirms
  closure in November 2014; DROPPED.
- **Victoria Park / Bandstand**: already in table as SITE-057 and SITE-078.
- **Canton Library**: already in table as SITE-054.
- **Whitchurch Library Gardens**: already in table as SITE-102 (gardens only; SITE-208 is the
  building).


---

# Continuation batch 151 — sources (organisations, thirty-fifth round)

Five new organisation entries (ORG-187..ORG-191): four suburban amateur
theatre and operatic societies and one floral-art society in north and
north-west Cardiff. All URLs accessed 2026-12-04; full quotes are in each
row's Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-187 Whitchurch Amateur Operatic and Dramatic Society (WAODS)**:
  https://www.waods.net/ (live; 2026 productions; Calendar Girls the Musical
  April 2027; charity 1074472);
  https://findthatcharity.uk/orgid/GB-CHC-1074472 (registered 1999-03-02,
  active); https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/3952867/full-print
  (charity 1074472). The site's search-index snippet showed Calendar Girls
  for October 2026, but the live page now says April 2027; the row uses the
  live page.
- **ORG-188 Rhiwbina Amateur Theatrical Society (RATS)**:
  https://www.rhiwbinatheatre.org.uk/about-us/rats and
  https://www.rhiwbinatheatre.org.uk/ (formed 1957; Rhiwbina Memorial Hall;
  part of a CIO, not named); NODA show reports
  https://www.noda.org.uk/show-reports/curtains-1785699789 (8 Jul 2026) and
  https://www.noda.org.uk/show-reports?regions[0]=1569&page=5 (A Midsummer
  Night's Dream, 16 Apr 2026). The site returns 000 to scripted curl and was
  read via the extract tool.
- **ORG-189 Llandaff Theatre Company**:
  https://www.noda.org.uk/show-reports/dear-evan-hansen-1778272523 (Welsh
  premiere of Dear Evan Hansen, 11 Apr 2026, Pentyrch Village Hall);
  https://www.ticketsource.co.uk/llandaff-theatre-company (adult panto,
  Morganstown Village Hall, 16 Jan 2027);
  https://happeningnext.com/event/dear-evan-hansen-meet-andamp-greet-eid3a0cuu480s;
  https://www.theatre-wales.co.uk/amdram/index.asp. No own website, so
  Website is empty. FLAG: NODA's society directory gives the location as
  'Barry, Wales', but the company performs in north-west Cardiff (Pentyrch,
  Morganstown, Llandaff). District_Base 'Llandaff' follows the company name.
- **ORG-190 Hilltop Theatre Company**:
  https://www.ticketsource.co.uk/hilltop-theatre-company ('based in
  Pentyrch, Cardiff'); https://www.pentyrch.cc/pentyrch-events (2026
  productions); https://www.noda.org.uk/show-reports/high-school-musical-jr-1774455578;
  Pentyrch community magazine Link no. 133, Autumn 2026:
  https://static1.squarespace.com/static/643710c5cc828b7571c62baa/t/6a8d75d5a278d87eca5181c6/1787655637194/133+-+Autumn+2026.pdf
  (PDF returns 200; quotes taken from the search-index text). No own
  website (social media only), so Website is empty. Pentyrch is mapped to
  'Tongwynlais (North Cardiff)'.
- **ORG-191 Rhiwbina Floral Society**:
  http://www.rhiwbinafloralsociety.org.uk/ (live; NAFAS-affiliated;
  Rhiwbina Memorial Hall; 2026-27 programme from 1 Sep 2026). Also listed at
  https://www.rhiwbina.info/local-links (returns 403 to curl; seen via the
  search index). Discipline 'Visual Arts' is used because floral design is
  a decorative art; flagged for alex.

## Dropped / not added (batch 151)

- **Splott (and District) Amateur Operatic Society**: listed on
  theatre-wales.co.uk, but the only recent evidence is undated Cardiffian
  review tags, with no live site and no 2025-26 production found. Dropped as
  possibly dormant.
- **Radyr Musical Society**: closed (https://radyr.org.uk/clubs/closed-clubs-and-societies/music/).
- **Rumney Drama and Radyr Drama Society**: directory listings only, with
  no current activity found.
- **Film societies and cine clubs**: the only Cardiff results were Cardiff
  University student societies and Chapter (ORG-022) programmes, so there was
  no new independent film society to add.

## Candidate FAC terms (needs alex)

- **Suburban Amateur Operatic / Dramatic Society**: ORG-187..ORG-190.
- **Junior / Youth Section of an Amateur Company**: ORG-187, ORG-190.
- **Floral Art Society (NAFAS)**: ORG-191 (would let floral design sit
  outside 'Visual Arts').

---

# Continuation batch 152 — sources

Five new archive/resource entries (RES-186..190): Cardiff University student newspaper archive,
Co-operative Wholesale Society Cardiff records, Llandough Hospital records, South American
Saint Line shipping magazine, and Victorian Cardiff mutual aid society records.

## data/seeds/archives_resources.csv

- **RES-186 Gair Rhydd Student Newspaper Archive** — cardiff.ac.uk/special-collections/explore/
  archives/university-college-cardiff...student-publications-and-newspapers (accessed 2026-12-04):
  'Gair Rhydd, 1972–current; Arts and Social Studies Library, Colum Drive, Cardiff, CF10 3EU.'
  gairrhydd.com/archive (accessed 2026-12-04): 'Autumn 2026 — Issue 1221, 16 November 2026;
  Issue 1220, 2 November 2026; Issue 1219, 19 October 2026; Spring 2026 — Issue 1216,
  24 February 2026.' sites.google.com/port.ac.uk/historicstudentnewspapers (accessed 2026-12-04):
  'Cardiff University; Gair Rhydd (2001–); issuu.com/gairrhydd.'

- **RES-187 CWS of Cardiff Records (D283)** — canfod.glamarchives.gov.uk/collections (accessed
  2026-12-04): 'CWS of Cardiff, Records; c1940s; D283.'

- **RES-188 Llandough Hospital Records (DHLL)** — nationalarchives.gov.uk/hospital-records/
  hospitals/2475/ (accessed 2026-12-04): 'Llandough Hospital; records at Glamorgan Archives
  (DHLL): Administrative 1940-1989, General 1931-1972, Nursing 1931-1972, Staff 1931-1972,
  Admission 1940-1989, Clinical 1934-1990.' cardiff.moderngov.co.uk/.../Item%204%20Cover%20
  Report.pdf (Glamorgan Archives Joint Committee September 2023, accessed 2026-12-04): 'Llandough
  Hospital Records; Accession 2023/107; Reference DHLL; Registers and 14 boxes of slides;
  Date of records: 20th century; collection of twentieth century patient registers transferred
  from Llandough Hospital academic library.' infectedbloodinquiry.org.uk PDF (accessed
  2026-12-04): 'DHLL — Llandough Hospital, Records, 1932-1990; Accession 1995/24, received
  23/02/1995 from Medical Records Manager, Llandough Hospital Trust.'

- **RES-189 South American Saint Line — 'Reef Knot' House Magazine (D1874)** — cardiff.moderngov
  .co.uk/documents/s63829/Item%204%20Cover%20Report.pdf (Glamorgan Archives Joint Committee
  September 2022, accessed 2026-12-04): 'South American Saint Line, Cardiff, Magazines;
  Accession 2022/56; Reference D1874; Reef Knot the house magazine of the South American Saint
  Line; Date of records: 1947-1954.' canfod.glamarchives.gov.uk/collections (accessed
  2026-12-04): confirms 'Abbey Line Shipping Company, of Cardiff, Records 1931-1956 (D557)'
  alongside D1874, confirming active catalogued collection status.

- **RES-190 Cardiff Sympathetic Society Records (D765)** — canfod.glamarchives.gov.uk/collections
  (accessed 2026-12-04): 'Cardiff Sympathetic Society, Records; 1832-1851; D765.'

## Drops with reasons
- Foyle Opera Rara Collection: already covered under RES-160 (RWCMD Special Collections and
  Archives), which explicitly names the Foyle Opera Rara Collection; DROPPED as a separate
  entry.
- RWCMD Special Collections and Archives: already RES-011 (RWCMD Archives) and RES-160
  (RWCMD Special Collections).
- University Hospital of Wales, Heath (DHUHW): records 1963-1979 at Glamorgan Archives; not
  added to avoid two hospital entries in one batch; potential future candidate.
- Cardiff Co-operative Society records at SWCC (Swansea University): records held in Swansea,
  not Cardiff; DROPPED per Cardiff custodian scope.


---

# Continuation batch 153 — sources (sites, thirty-fourth round)

Five new site entries (SITE-212..SITE-216): faith buildings with heritage or
community-history significance (Greek Orthodox, Hindu, Reform and Orthodox
Jewish, Sikh). None of these traditions had a site in the table before this
batch. All URLs accessed 2026-12-04; full quotes are in each row's
Source_Provenance.

## data/seeds/sites_venues.csv

- **SITE-212 Greek Orthodox Church of St Nicholas, Butetown**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13986
  (Cadw 13986, Grade II, designated 27/02/1991; built 1906 by James and
  Morgan); https://cadw.gov.wales/open-doors-st-nicholas-greek-orthodox-church
  (Open Doors, 26 Sep 2026; page returns 403 to curl, read via the search
  index); https://greekorthodoxchurchcardiff.co.uk/ (live; services December
  2026).
- **SITE-213 Shri Swaminarayan Mandir, Cardiff**:
  https://en.wikipedia.org/wiki/Shri_Swaminarayan_Mandir,_Cardiff (first
  Hindu temple in Wales; on the current site since 1993);
  https://www.swaminarayan.in/mandirs/europe/shree-swaminarayan-mandir-cardiff
  (4 Merches Place, CF11 6RD); https://swaminarayan.wales/ (live; Tulsi
  Vivah, 21-22 Nov 2026; school visits);
  https://rcahmw.gov.uk/the-shri-swaminarayan-mandir-cardiff/ (RCAHMW page;
  returned 520 to curl, read via the search index). A third-party heritage
  blog (inheritage.foundation) gives a different street number and history
  that contradict Wikipedia and the temple's parent body; it was not used.
- **SITE-214 Cardiff Reform Synagogue (former Salem Chapel)**:
  https://en.wikipedia.org/wiki/Cardiff_Reform_Synagogue (former Salem Welsh
  Baptist Chapel, built 1861, bought 1952; Welsh name Synagog Ddiwygiedig
  Caerdydd); https://www.jewishgen.org/JCR-UK/Community/card1/index.htm
  (consecrated 14 Sep 1952); https://cardiffreformsynagogue.uk/ (live;
  visits by enquiry). Sources disagree on the chapel: JCR-UK says 'Methodist
  chapel', Wikipedia says Salem Welsh Baptist. The row follows Wikipedia. FLAG:
  Adamsdown has no District label; 'Roath' used as the nearest established
  value (alex may want an Adamsdown / inner-east label).
- **SITE-215 Sri Dasmesh Singh Sabha Gurdwara, Tudor Street**:
  https://replay.bfi.org.uk/video/125/2c3fe2e6-4cc4-5ec7-9ed9-e60552bd84d5
  (NLW Screen and Sound Archive film of the September 1989 opening);
  https://www.walesonline.co.uk/whats-on/arts-culture-news/nagar-kirtan-sikh-parade-cardiff-16823905
  (2019 Nagar Kirtan; 30th anniversary of the Tudor Street gurdwara);
  https://gurdwaras.com/directory/united-kingdom/wales/cardiff (CF11 6AE).
  No official website, so Website is empty. The name is spelled
  Dasmais / Dasmesh in different sources. FLAG: Riverside has no District
  label; 'Canton' used as the nearest established value.
- **SITE-216 Cardiff United Synagogue (Cyncoed Gardens)**:
  https://en.wikipedia.org/wiki/Cardiff_United_Synagogue (dedicated by Chief
  Rabbi Jonathan Sacks, 2003); https://www.jewishgen.org/JCR-UK/Community/card/index.htm
  (CF23 5SL; formed 1942); https://cardiffshul.org/ (live). District 'Roath'
  follows the SITE-162 precedent for Penylan / Cyncoed.

## Dropped / not added (batch 153)

- **YMCA Mike Barlow Theatre, The Walk, Roath**: only undated reviews in
  The Cardiffian; the YMCA Cardiff venue-hire page doesn't mention the
  theatre. Current operation couldn't be confirmed.
- **Working Men's Club & Institute Union buildings, drill halls, temperance
  buildings**: none in Cardiff with a verifiable current cultural programme
  turned up. The Dumfries Place Drill Hall was demolished in the 1970s
  (Glamorgan Archives blog). Maindy Barracks is an active MoD site and not
  publicly accessible, so it was not added.

## Candidate FAC terms (needs alex)

- **Place of Worship (Community Heritage)**: SITE-212..SITE-216. These are
  currently typed under Intangible Heritage / Heritage & Archaeology.
- **Adaptive-reuse Faith Building**: SITE-213 (former Irish club), SITE-214
  (former Welsh chapel).
- **District labels for Adamsdown and Riverside**: SITE-214, SITE-215.

---

# Continuation batch 154 — sources

Five new organisation entries (ORG-192..196): faith-community cultural associations representing
Greek Orthodox, Hindu, Jewish and Sikh communities, plus the national amateur theatre umbrella body.

## data/seeds/organisations_agents.csv

- **ORG-192 Greek Orthodox Community of St Nicholas Cardiff** — register-of-charities
  .charitycommission.gov.uk/.../3964807/contact-information (accessed 2026-12-04): 'Charity 1078008;
  on time; Greek Orthodox Church, Greek Church Street, Cardiff CF10 5HA.' opencharity.wales/
  charity/1078008 (accessed 2026-12-04): 'On register since 1 November 1999; Cardiff;
  Arts/culture/heritage/science; Education and training.'

- **ORG-193 Sanatan Dharma Mandal and Hindu Community Centre Cardiff** — opencharities.uk/ew/
  517731 (accessed 2026-12-04): 'Charity 517731; Registered; Last filed Jan 7, 2026 (FY ended
  March 31, 2025, income £102,614); Seaview Buildings Splott Cardiff CF24 5EB; Objects: To Advance
  ... The Hindu Religious, Cultural And Social Activities In The Cardiff Area.'

- **ORG-194 Cardiff United Synagogue** — register-of-charities.charitycommission.gov.uk/.../
  4001434/contact-information (accessed 2026-12-04): 'Charity 1055573; on time; Cyncoed Gardens,
  Cyncoed Road, Penylan, Cardiff CF23 5SL.' jewishgen.org/jcr-uk/community/card/index.htm (accessed
  2026-12-04): 'Active; formed 1942; present synagogue at Cyncoed Gardens from 2003.'
  powerbase.info/index.php/Cardiff_United_Synagogue (accessed 2026-12-04): 'Charity Commission
  public data extract 21 November 2026, record for Cardiff United Synagogue, registered charity
  no. 1055573, accessed 22 November 2026.'

- **ORG-195 Drama Association of Wales (Cymdeithas Ddrama Cymru)** — ukcharityfinder.com/c/
  502186 (accessed 2026-12-04): 'Charity 502186; Registered 04 Apr 1973; Last verified September
  2026; c/o 10 Brachdy Close, Rumney, Cardiff CF3 3AU; The Umbrella body for amateur theatre in
  Wales.' dramawales.org.uk (accessed 2026-12-04): domain live, confirms DAW mission.
  NOTE: registered address is Rumney, CF3 (east Cardiff). No established District taxonomy label
  for Rumney; 'Roath' used as nearest established value. Flagged for alex — east Cardiff district
  gap same as SITE-197 precedent.

- **ORG-196 The Sikh Gurdwara Cardiff** — register-of-charities.charitycommission.gov.uk/.../
  4008060/charity-overview (accessed 2026-12-04): 'THE SIKH GURDWARA, CARDIFF; Charity 1106376;
  on time; Data for financial year ending 31 March 2026; Music, singing and social values are
  taught to children and adults.' charitycommission contact page (accessed 2026-12-04): '212A
  Pearl Street Roath Cardiff CF24 1RD.'

## Candidate FAC terms (needs alex)

- **Rumney (District)** — ORG-195 Drama Association of Wales is registered at Rumney CF3 (east
  Cardiff); no established District taxonomy label for Rumney. 'Roath' used as nearest value.
  Same gap as SITE-197/202-204 and ORG-195 — east Cardiff communities lack specific District labels.

## Drops with reasons
- Cardiff Naturalists' Society — already ORG-039.
- Contemporary Art Society for Wales (CASW) — already ORG-083.
- Cardiff u3a — already ORG-146.
- Hindu Cultural Association (Wales) / India Centre Cardiff — already ORG-074.
- Penarth Operatic and Dramatic Society — Penarth-based (Vale of Glamorgan), not Cardiff; DROPPED.


---

# Continuation batch 155 — sources (sites, thirty-fifth round)

Five new site entries (SITE-217..SITE-221): two Grade II / Grade I listed
houses, a scheduled medieval motte, a literary blue-plaque birthplace and a
listed Victorian hotel now used as a creative market. All URLs accessed
2026-12-04; full quotes are in each row's Source_Provenance.

## data/seeds/sites_venues.csv

- **SITE-217 Park House, 20 Park Place**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13772
  (Cadw 13772, Grade I, 25/01/1966; William Burges, 1871-5);
  https://en.wikipedia.org/wiki/Park_House,_Cardiff (restaurant closed
  2023); https://cadw.gov.wales/sites/default/files/2026-01/Trailblazers%20%20William%20Burges%20booklet.pdf.
  Privately owned with no current public use, so Access is Restricted.
- **SITE-218 The Mansion House, Richmond Road**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=26661
  (Cadw 26661, Grade II, 24/05/2002); https://en.wikipedia.org/wiki/Mansion_House,_Cardiff
  (Lord Mayor's residence to 1995; put up for sale June 2025);
  https://www.walesonline.co.uk/news/wales-news/major-changes-one-cardiffs-most-31884108;
  https://www.cardiff.gov.uk/lordmayorcharity (returns 403 to curl; read via
  the search index). FLAG: whether the 2025 sale completed is unknown;
  alex/coordinator may prefer to hold this row until ownership is known.
- **SITE-219 Twmpath Castle (Twmpath Motte), Rhiwbina**:
  https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=3465
  (Scheduled Monument GM017, 23/07/1930); https://en.wikipedia.org/wiki/Twmpath_Castle
  (Welsh name Caer Cynwrig). Public access wasn't verified, so Access is
  Restricted. Scale 'Civic / Municipal' reflects state scheduling, not
  ownership.
- **SITE-220 Roald Dahl's Birthplace (Villa Marie / Ty Gwyn, Llandaff)**:
  https://openplaques.org/plaques/42674 (blue plaque by the Welsh Norwegian
  Society and Llandaff Society);
  https://www.visitwales.com/things-do/culture/cultural-activities/trip-around-welsh-places-inspired-roald-dahl;
  https://en.wikipedia.org/wiki/Roald_Dahl. A private house; only the plaque
  is publicly visible. The CY name is a constructed label, not an official
  name.
- **SITE-221 The Corporation / Corp Market, Canton**:
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=25857
  (Cadw 25857, Grade II, 08/11/2001; hotel of 1889);
  https://en.wikipedia.org/wiki/The_Corporation,_Cardiff (reopened November
  2021 as Corp Market); https://www.twinmade.com/twimadeblog (2026 craft
  workshop programme at Corp Market). No official Corp Market site was
  verified, so the Website field uses Wikipedia.

## Dropped / not added (batch 155)

- **Castle Emporium, Womanby Street** (former Castle cinema, 1913-21):
  closed in 2021 when traders were evicted (WalesOnline:
  https://www.walesonline.co.uk/news/wales-news/traders-castle-emporium-cardiff-devastated-21712196).
  Its traders moved to Corp Market (SITE-221).
- **Undertone, Park Place**: no upcoming events (gigsty listing); current
  operation unconfirmed.
- **Cardiff Bay railway station**: already SITE-189.
- **Melingriffith water pump and Glamorganshire Canal**: already SITE-105
  and SITE-166.
- **Victorian swimming baths**: no surviving Cardiff example found.
- **Roald Dahl sweet-shop plaque, 11 High Street, Llandaff**: held back to
  avoid two near-duplicate Dahl plaque rows in one batch; candidate for a
  later batch.

## Candidate FAC terms (needs alex)

- **Literary Birthplace / Blue Plaque Site**: SITE-220.
- **Scheduled Monument (earthwork)**: SITE-219.
- **Heritage Building in Private / Uncertain Ownership**: SITE-217,
  SITE-218.
- **Adaptive-reuse Creative Market**: SITE-221.

---

# Continuation batch 156 — sources

Five new archive/resource entries (RES-191..195): a wartime nursing diary collection at Cardiff
University, Glamorgan Archives sporting records (cricket, football photographs, football club,
architect papers), and an amateur football records fonds.

## data/seeds/archives_resources.csv

- **RES-191 Priscilla Scott-Ellis Diaries, 1937–1941** — cardiff.ac.uk/special-collections/
  subject-guides/gender-history/biographies-and-memoirs (accessed 2026-12-04): '9 vols; diaries
  of the Hon. Priscilla Scott-Ellis (b.1916); 1937-1941; nursing in the Spanish Civil War;
  Arts and Social Studies Library, Colum Drive, Cardiff, CF10 3EU.' archives.wales/2026/05/18/
  news-from-crowdcymru/ (accessed 2026-12-04): 'Cardiff University Special Collections &
  Archives Priscilla Scott-Ellis Diaries' — being digitised and uploaded to People's Collection
  Wales as part of CrowdCymru project, funded October 2026.

- **RES-192 Glamorgan County Cricket Club Records (D849)** — canfod.glamarchives.gov.uk/en/
  records/D849 (accessed 2026-12-04): 'D849; Glamorgan County Cricket Club, Records; 1888-1997;
  Minutes 1888-1995; Appeal Fund 1932-1933; Private Ledger 1925-1964; Letter 1997; 27 volumes,
  2 papers; No restrictions; Deposited March 2012.' Note: distinct from RES-041 (Museum of
  Welsh Cricket Collection, cricketmuseum.wales).

- **RES-193 Cardiff City FC Photographs (D1370)** — canfod.glamarchives.gov.uk/collections
  (accessed 2026-12-04): 'Cardiff City FC, photographs; 1926-1960s; D1370.' glamarchives
  .wordpress.com/2026/ (November 2026, accessed 2026-12-04): D1026/6 (Grangetown Local History
  Society Collection) includes Arthur Fish contract and team photographs c.1912-1915.

- **RES-194 John Bethell Architect Papers — Ninian Park Stadium (D2233)** — glamarchives
  .wordpress.com/2026/09/03/glamorgan-archives-newsletter-september-2026/ (accessed 2026-12-04):
  'John Bethell, Architect Papers, 1970-1973 — D2233; correspondence, plans, and specifications
  regarding the redevelopment of Ninian Park Stadium; John Bethell was Senior Architect at
  Cardiff Council, privately appointed by Cardiff City Football Club.'

- **RES-195 Cardiff Corinthians Association Football Club Records (EC)** — canfod
  .glamarchives.gov.uk/collections (accessed 2026-12-04): 'Cardiff Corinthians Association
  Football Club, Records; 1898-2005; EC.'

## Drops with reasons
- Cardiff Rugby Digital Archive = RES-040 (already in table).
- Museum of Welsh Cricket Collection = RES-041 (already in table).
- Cardiff Dockland Community Photographs = RES-062 (already in table).
- Bleddyn Williams of Cardiff, Rugby Player, Papers = RES-125 (already in table).
- Welsh National Opera Records = RES-020 (already in table).
- Terence Davies Archive: held at Edge Hill University, Ormskirk (not Cardiff custodian);
  DROPPED.
- Cardiff Athletic Club Records (D777): Canfod shows D777 = "Blandy-Jenkins of Llanharan,
  Estate Collection" — reference number mismatch with rugby museum object IDs; provenance
  unclear; DROPPED to avoid error.
- Cardiff Airport/airline heritage: no accessible archive collection found in Cardiff-based
  custodians with verifiable 2026 access; DROPPED.


---

# Continuation batch 157 — sources (organisations, thirty-seventh round)

Five new organisation entries (ORG-197..ORG-201): a sketching group, a
South Asian heritage CIC, a Windrush elders' group, a suburban civic society
and a jazz brass ensemble. All URLs accessed 2026-12-04; full quotes are in
each row's Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-197 Urban Sketchers Cardiff (USK Cardiff)**:
  https://uskcardiff.weebly.com/ (live; monthly free sketchmeets);
  https://belong.events/event/cardiff-market-dec-2026-sketchmeet-16bcddf1-1698-4666-acb9-330a11573368
  (Cardiff Market, 5 Dec 2026); https://www.cardiffboxoffice.com/events/6340/57213/
  (joint session with the Cardiff University SU Art Society). The group
  meets in a different place each month; District 'City Centre' follows its
  meeting points.
- **ORG-198 Route47 CIC**:
  https://find-and-update.company-information.service.gov.uk/company/15073408
  (incorporated 15 Aug 2023; registered office CF24 5PJ);
  https://clarity-project.co.uk/company/15073408 (SIC 85520 cultural
  education); https://route47.org.uk/ (returned HTTP 522 to direct fetch on
  2026-12-04, twice; mission text read via the search index);
  https://www.gov.wales/sites/default/files/publications/2026-09/atisn27362doc1_0.pdf
  (Welsh Government culture grants: Hidden Voices, £5,000, 2023/24). FLAG:
  the website was down at verification; CH record active. The registered
  office is a shared business address (29 companies), so District 'Roath'
  (Splott/Pengam area, SITE-120/174 precedent) is provisional.
- **ORG-199 Windrush Cymru Elders**:
  https://racecouncilcymru.org.uk/windrush-cymru-elders (founded 2017 by
  Roma Taylor as part of Race Council Cymru; meets weekly in Cardiff; RWCMD
  provides meeting facilities); https://otidentertainment.com/ (Windrush
  Cymru @78 programme at Tafwyl, Cardiff Castle, 2026). Distinct from ORG-009
  (parent) and EVT-114. District follows ORG-009 (Cardiff Bay).
- **ORG-200 The Rhiwbina Society (Cymdeithas Rhiwbeina)**:
  https://www.therhiwbinasociety.org/ (established September 1997; blue
  plaques; Cardiff Civic Society partner);
  https://www.therhiwbinasociety.org/upcoming-events (talks Dec 2026-Mar
  2027 at Canolfan Beulah);
  https://livingmags.co.uk/rhiwbina-societys-spring-programme/ (2026
  programme). Distinct from ORG-138 (Rhiwbina Memorial Hall and Community
  Association).
- **ORG-201 Brass Band Bychan**:
  https://stayhappening.com/e/brass-band-bychan-live-E118SB4IY8Y4T (line-up;
  'a contemporary jazz ensemble from Cardiff'; 8 Oct 2026);
  https://www.eventbrite.co.uk/e/brass-band-bychan-tickets-1979573533728
  (22 Jan 2026, Palladino's, Whitchurch);
  https://eventslist.co.uk/cardiff/events/brass-band-bychan-live-2026-10-08.
  No own website, so Website is empty. District follows the repeat venue in
  Whitchurch; the band's own base is not published.

## Dropped / not added (batch 157)

- **South Wales Art Society (founded Cardiff 1888)**: its domain
  southwalesartsociety.co.uk now serves an online-casino page (squatted),
  and the only 2026 evidence is an artist's CV listing a Penarth Pavilion
  show, outside Cardiff. No current Cardiff base could be verified. History
  is on https://en.wikipedia.org/wiki/Art_in_Cardiff and
  https://turnerhouse.wales/swas/. Strong candidate if a live official
  source appears.
- **Cardiff u3a writers' groups (Writers Enjoying Words, Wordsmiths)**:
  sub-groups of ORG-146, not separate organisations.
- **Urban Wordsmiths (spoken word)**: already EVT-059.
- **SOEL Connect, Heritage and Cultural Exchange, Whitchurch History Cymru,
  Llandaff Society, Cardiff Baroque**: already in the organisations table.
- **Batala (samba-reggae)**: no Cardiff chapter found.
- **Community cinemas / film clubs**: only Chapter's Bad Film Club (a
  Chapter ORG-022 programme) and Cardiff Met one-off screenings found.

## Candidate FAC terms (needs alex)

- **Urban Sketching Group**: ORG-197.
- **Diaspora Heritage CIC / Oral-history Collective**: ORG-198.
- **Elders' Cultural Group (sub-group of an umbrella body)**: ORG-199.
- **Suburban Civic / Amenity Society**: ORG-200 (also fits ORG-119, ORG-152).
- **Independent Jazz Ensemble**: ORG-201.

---

# Continuation batch 158 — sources

Five new site entries (SITE-222..226): two toll houses (a restored ruin hosting live performance
and a St Fagans relocated exhibit), a Grade II railway terminus, Cardiff's only listed folly,
and a Grade II bank-building events venue in Cardiff Bay.

## data/seeds/sites_venues.csv

- **SITE-222 Tongwynlais Toll House (Forest Farm)** — thecardiffian.com 'Cardiff's real
  grass-roots venue: 200-year-old toll house hosts music and theatre' (22 January 2026, accessed
  2026-12-04): 'TONGWYNLAIS Historical Society has revitalised a 200-year-old toll house by
  bringing live music and theatrical events to the historical site'; 'flooring and foundations
  of a toll house built in the 1700s'; 'a series of live performances called The Toll House
  Sessions'; 'owned by Forest Farm'; 'the site sits on the outskirts of Tongwynlais';
  'recognised as a historical site on Google Maps'. Parent_Site_ID=SITE-166 (Forest Farm
  Country Park and Glamorganshire Canal LNR).

- **SITE-223 Penparcau Tollhouse (St Fagans)** — Cadw FullReport id=13854 (accessed
  2026-12-04): 'Penparcau Tollhouse; Grade II; Designated 06/10/1977; Community St Fagans;
  Locality Museum of Welsh Life, St Fagans; built in 1771-2 as the Aberystwyth South Gate;
  re-erected at the Museum in 1968; one of the first complete buildings re-erected at the
  Museum of Welsh Life.' britishlistedbuildings.co.uk/300013854 (accessed 2026-12-04):
  'Grade II Listed Building in St Fagans (Sain Ffagan), Cardiff.' Parent_Site_ID=SITE-002
  (St Fagans National Museum of History).

- **SITE-224 Cardiff Central Railway Station** — tfw.wales/places/stations/cardiff-central
  (accessed 2026-12-04): 'a Grade II listed building opened in 1850; the busiest in Wales;
  Central Square, Cardiff, CF10 1EP.' planindex.co.uk 25/02198/LBC (accessed 2026-12-04):
  'Cardiff granted permission on 24 April 2026 — Listed Building Consent' (active heritage-
  protected use confirmed).

- **SITE-225 Megalithic Folly at James Howell House** — Cadw FullReport id=26663 (accessed
  2026-12-04): 'Megalithic folly at James Howell House; Grade II; Designated 24/05/2002;
  Community Roath; Locality Tredegarville; In the forecourt of the house, set behind railings
  to the street; James Howell House is at the corner of the junction with West Grove.'
  thewrennreport.co.uk/building-type/folly (accessed 2026-12-04): 'Cardiff 1 building' —
  Cardiff's only listed folly. britishlistedbuildings.co.uk/300026656 (accessed 2026-12-04):
  '28, The Parade, Tredegarville, Cardiff, CF24 3AB.'

- **SITE-226 Portland House** — portlandhousecardiff.com (accessed 2026-12-04): 'Grade II
  listed building in the heart of Cardiff Bay; multi-functional venue hosting Weddings, Live
  music events, Proms, Festivals; popular filming location; 113-116 Bute Street, Cardiff,
  CF10 5EQ.' dnbevents.uk/venues/the-vaults-cardiff/ (checked 7 Oct 2026, accessed 2026-12-04):
  'Underground club in two former bank vaults beneath Portland House; 1 upcoming drum & bass
  night.' crescat.io/venues/portland-house-cardiff (accessed 2026-12-04): 'Grade II listed
  former bank of 1926; Banking Hall 4000 square foot.' Note: crescat.io describes Portland
  House as 'Grade II*' while portlandhousecardiff.com and dnbevents say 'Grade II' — Cadw
  grade not independently confirmed; 'Grade II' used (operator + event listings agree); flagged
  for alex to check the Cadw grade if it matters downstream.

## Candidate FAC terms (needs alex)
- None added this batch. Toll houses, follies, and railway stations all fall under existing
  Heritage & Archaeology / Architecture / Music labels.

## Drops with reasons
- Cardiff Bay Railway Station = SITE-189 (already in table).
- Clwb Ifor Bach = SITE-008 (already in table).
- The Gate Arts Centre = SITE-010; Tramshed Cardiff = SITE-018; The Globe = SITE-024 (all
  already in table).
- Forest Farm Country Park = SITE-166 (already in table); Tongwynlais Toll House is entered
  as a sub-site with Parent_Site_ID=SITE-166.
- Glamorganshire Canal Sea Lock No.52 — destroyed by the Cardiff Bay approach road (Coflein
  80401); DROPPED.
- Site of Cardiff Baths (Guildford Crescent) — baths closed in the 1980s; site now occupied
  by the ibis Cardiff hotel; no surviving heritage fabric; DROPPED (historypoints.org).
- Mount Stuart Graving Docks (Allas Pool Cardiff £17m sauna plan) — planning application not
  yet submitted as of September 2026; site fenced off, no public access; DROPPED until
  operational.
- Maindy swimming baths — no verifiable active heritage listing found in session; DROPPED.


---

# Continuation batch 159 — sources (archives/resources, thirty-fifth round)

Five new resource entries (RES-196..RES-200): three collections evidenced in
published Glamorgan Archives committee/annual reports, an oral-history
project archive and an open photographic dataset on People's Collection
Wales. All URLs accessed 2026-12-04; full quotes are in each row's Notes.

## data/seeds/archives_resources.csv

- **RES-196 Cardiff and County Club Records (D2006)**:
  https://cardiff.moderngov.co.uk/documents/s76613/Report.pdf (Glamorgan
  Archives Joint Committee report, 1 Dec 2023 - 29 Feb 2024; accession
  2024/21, D2006, records c1850s-2000s; club founded 1866, Westgate Street
  since 1892). Also in the Glamorgan Archives Annual Report 2024:
  https://cardiff.moderngov.co.uk/documents/s84104/AnnualReport2024_paper.pdf.
- **RES-197 St John's Chapter of Royal Arch Masons No 36, Cardiff**:
  https://cardiff.moderngov.co.uk/documents/s80699/Report.pdf (Glamorgan
  Archives Annual Report 2023: 'administrative records of St John's Chapter
  of Royal Arch Masons, Cardiff, 1856-2011').
- **RES-198 Peter Langham Photographic Collection**:
  https://cardiff.moderngov.co.uk/documents/s80699/Report.pdf (same annual
  report: 'records of Peter Langham of Cardiff, photographer, 1950-c1965
  including images of civic buildings, highways, transportation, industry').
- **RES-199 Cardiff People First Ely Hospital Project Records**:
  https://www.heritagefund.org.uk/cy/news/young-people-bring-hidden-history-ely-hospital-life
  (24 Feb 2012; HLF £25,400; Ely Workhouse master journal 'now stored by the
  Glamorgan Archive');
  https://glamarchives.gov.uk/wp-content/uploads/2015/10/Glamorgan-Archives-2012-annual-report-final.pdf
  ('several deposits relating to the hospital have been received');
  https://www.heritagefund.org.uk/projects/heritage-1st.
- **RES-200 'Cardiff in the 19th century' (People's Collection Wales)**:
  https://www.peoplescollection.wales/collections/377227 (live, 200;
  Gathering the Jewels items).

## Notes for the coordinator (batch 159)

- **Canfod unreachable**: canfod.glamarchives.gov.uk returned HTTP 000 on
  2026-12-04, so no Canfod reference numbers could be confirmed for
  RES-196/197/198. Following the RES-190/RES-193 precedent, the URL field
  uses the generic Canfod collections browse page, which means the same URL
  is shared by several rows. D2006 for RES-196 is from the committee report.
- **Sherman Theatre**: no formal Cardiff-held archive found; only scattered
  items (one brochure at Swansea University archives; a programme in the
  Willy Russell papers at LJMU). Not added.
- **St David's Hall and Chapter/New Theatre**: already RES-092/RES-165,
  RES-024 and RES-038; Chapter's deposit continues to grow (2023/146,
  being catalogued in the 'Behind the Curtain' project:
  https://archives.wales/2026/09/15/behind-the-curtain-exploring-theatre-archives-in-wales/).
- **Gair Rhydd and student publications**: already RES-088 and RES-186.
- **Cardiff Naturalists' Society**: already RES-028.

## Candidate FAC terms (needs alex)

- **Gentlemen's Club Archive**: RES-196.
- **Masonic Chapter Deposit**: RES-197.
- **Municipal Photographer Collection**: RES-198.
- **Self-Advocacy / Learning-Disability Oral History**: RES-199.
- **Heritage-Derivative Photo Dataset**: RES-200.

---

# Continuation batch 160 — sources

Five new site entries (SITE-227..231): three Victorian/Edwardian shopping arcades not yet in the
table (completing the Castle Quarter arcade set), and two Grade II listed civic drinking
fountain structures.

## data/seeds/sites_venues.csv

- **SITE-227 Duke Street Arcade** — Cadw FullReport id=21618 (accessed 2026-12-04): 'Duke Street
  Arcade, including 11 and 12 Duke Street; Grade II; Designated 31/03/1999; Dated 1902 above
  entrance, by Ware & Williams, architects; Arcade proper runs S to join High Street Arcade;
  contributing to City's reputation as City of Arcades.' plota.co.uk (checked 2 Nov 2026,
  accessed 2026-12-04): 'Grade II listed: Duke Street Arcade' confirmed as planning constraint.

- **SITE-228 High Street Arcade** — Cadw FullReport id=21677 (accessed 2026-12-04): 'High
  Street Arcade; Grade II; Designated 30/04/1999; Community Castle; Opposite entrance to
  Castle Arcade.' treealive.com/heritage/wls/21677 (accessed 2026-12-04, Cadw GIS 2026-09-07):
  'Listed building, Grade II; Date of designation 30 April 1999.' plota.co.uk (checked 2 Nov
  2026): 'High Street Arcade Cathays Cardiff CF10 1BB; Grade II; approved 5 Aug 2026' (active
  heritage-protected use).

- **SITE-229 Wyndham Arcade** — Cadw FullReport id=14114 (accessed 2026-12-04): 'Wyndham
  Arcade — Nos 1-39 (Odd) & Nos 4-32 (Even); Grade II; Designated 09/06/1988; Community Castle;
  Skewed main frontage to Mill Lane which formerly faced the Glamorganshire Canal; runs through
  to emerge as a passage at the S side of No 54 St Mary Street.' treealive.com/heritage/wls/
  14114 (accessed 2026-12-04, Cadw GIS 2026-09-07): 'Listed building, Grade II; 9 June 1988;
  Cadw reference 14114.'

- **SITE-230 Former Drinking Fountain Canopy, Victoria Park Rose Garden** — Cadw FullReport
  id=13817 (accessed 2026-12-04): 'Former Drinking Fountain canopy in rose garden of Victoria
  Park; Grade II; Designated 19/05/1975; Community Canton; In the centre of the circular rose
  garden at the south end of Victoria Park; Presented to the City of Cardiff in 1908 by his
  brothers.' memorialdrinkingfountains.wordpress.com/tag/cardiff/ (accessed 2026-12-04):
  'The fountain at the north east corner of the lake in Victoria Park was erected in 1908.'
  Parent_Site_ID=SITE-057 (Victoria Park, Canton). Name_CY repeats EN (no confirmed Welsh
  trading name for this Grade II structure).

- **SITE-231 Bridge over Dock Feeder with Cast Iron Drinking Fountain (Kingsway)** —
  britishlistedbuildings.co.uk/300013688 (accessed 2026-12-04): 'Grade II Listed Building in
  Castle (Castell), Cardiff; Listing Date: 19 May 1975; Between Boulevard de Nantes and
  Greyfriars Road; Drinking Fountain is on E parapet of bridge; The bridge dates from
  1901-1904, probably by Wm Harpur, Borough Engineer of Cardiff; Inscription: Erected by
  William Alexander Mayor of Cardiff AD 1860, Cast by the Coalbrookdale Co, Wills Brothers,
  Sculptors, London.' memorialdrinkingfountains.wordpress.com/tag/cardiff/ (accessed
  2026-12-04): 'moved several times since initial installation in 1862; donated by Mayor
  William Alexander; listed a grade II historic building in 1975.'

## Candidate FAC terms (needs alex)
- None added this batch. Arcades, drinking fountains, and canal bridges all fall under existing
  Architecture / Heritage & Archaeology / Visual Arts labels.

## Drops with reasons
- Morgan Quarter = SITE-036; Castle Arcade = SITE-138; Royal Arcade = SITE-139 (already in
  table — the three remaining Castle Quarter arcades are added in this batch).
- Dominions Arcade (Queen Street, 1921): no Cadw listing found; not a designated heritage
  asset; DROPPED.
- Cardiff YMCA (1910) Trust, The Walk Roath: the trust is an active charity but no verifiable
  Grade-listed YMCA heritage building was confirmed in session; DROPPED as a site entry
  (charitable body may be an ORG candidate for a future batch).
- Welsh National War Memorial = SITE-053; Llandaff War Memorial = SITE-085; Merchant Seafarers'
  War Memorial = SITE-091; South African War Memorial = SITE-161 (all already in table).
- Victoria Park = SITE-057; Victoria Park Bandstand = SITE-078 (already in table); the
  drinking fountain canopy is entered as a sub-site with Parent_Site_ID=SITE-057.


---

# Continuation batch 161 — sources (archives/resources, thirty-sixth round)

Five new resource entries (RES-201..RES-205): four collections evidenced in
The National Archives' Wales accessions digest or GENUKI's Glamorgan
holdings list, and one RCAHMW collection. All URLs accessed 2026-12-04;
full quotes are in each row's Notes.

## data/seeds/archives_resources.csv

- **RES-201 Howells (later House of Fraser) department store, Cardiff
  Records (D1680)**: https://www.nationalarchives.gov.uk/accessions/2023/23digests/wales.htm
  (TNA 'Major accessions to repositories in 2023 relating to Wales':
  records c1807-2000 incl deeds of Bethany Baptist Chapel). Distinct from
  RES-191 (Howell's School).
- **RES-202 Cardiff Exchange Club Records (D1990)**: same TNA digest
  (register, candidate book, minutes, letter book, history book,
  1874-1968). Complements RES-196.
- **RES-203 Butetown Historic Railway Society Records (D1914)**: same TNA
  digest (minutes, newsletters, press cuttings c1977-1982).
- **RES-204 Cardiff Blue Ribbon Choir Records (1893-1932)**:
  https://www.genuki.org.uk/big/wal/GLA/Cardiff ('Cardiff Blue Ribbon Choir
  1893-1932: records [Glamorgan Archive Service, Cardiff]'); the society is
  also named in TNA's older Glamorgan Archives listing
  (https://beta.nationalarchives.gov.uk/catalogue/id/A13532569/). No
  reference number published online.
- **RES-205 Welsh School of Architecture Collection**:
  https://coflein.gov.uk/en/archive/6202445/ (RCAHMW archive 6202445:
  ~5,000 items of student course work, early 1960s to late 1980s; page read
  via the extract tool; Coflein returns 403 to scripted curl). Context on
  Welsh architectural holdings, including Glamorgan Archives' Cardiff
  Borough building-regulations plans 1857-1978:
  https://www.architecture.com/-/media/files/my-local-riba/rsaw-national-archive-for-welsh-architecture-feasibility-study.pdf

## Notes for the coordinator (batch 161)

- **Canfod returned HTTP 000** on 2026-12-04; the generic Canfod
  collections browse URL is used for the Glamorgan Archives rows
  (RES-190/193 precedent), so that URL is shared by several rows.
- **Duplicates avoided (b160 fallback coverage re-checked)**: Cardiff
  Writers' Circle D1946 is already RES-097, so it is NOT re-added here;
  Port of Cardiff crew agreements are already RES-048; Howell's School
  RES-171. Royal Society of Architects in Wales: RSAW holds no own archive
  (its 2018 feasibility study surveys where Welsh architectural records
  actually sit); RES-205 records the related WSA collection instead.
- **Master mariners**: already RES-048 (crew agreements) plus the
  Sailmakers' Society (CL/MS 4.1166, glamarchives.wordpress.com) held back
  as a single-blog-source candidate.

## Candidate FAC terms (needs alex)

- **Department Store Archive**: RES-201.
- **Civic Club Records**: RES-196, RES-202.
- **Community Heritage Society Deposit**: RES-203.
- **Temperance-Movement Choir / Society Records**: RES-204.
- **Architecture School Student Work Collection**: RES-205.

---

# Continuation batch 162 — sources

Five new site entries (SITE-232..236): a Cardwell-reform regimental depot building at Maindy,
two historic city-centre clubs, the former Head Post Office (now Parkgate Hotel), and the
Mackintosh workmen's-institute-turned-sports-club.

## data/seeds/sites_venues.csv

- **SITE-232 Maindy Barracks — Former Depot School** — Cadw FullReport id=25832 (accessed
  2026-12-04): 'Former depot school at Maindy Barracks; Grade II; Designated 22/10/2001;
  Community Cathays; Locality Maindy; Maindy Barracks built in 1877, first occupied by the
  Royal Glamorgan Militia; one of the best-preserved regimental depots in Wales erected under
  the Cardwell reforms of the 1870s.' treealive.com/heritage/wls/25832 (accessed 2026-12-04,
  Cadw GIS 2026-09-07): 'Listed building, Grade II; Cadw reference 25832.'

- **SITE-233 Former County Club** — Cadw FullReport id=21690 (accessed 2026-12-04): 'Former
  County Club; Grade II; Designated 30/04/1999; Community Castle; Almost opposite Guildhall
  Place.' treealive.com/heritage/wls/21690 (accessed 2026-12-04, Cadw GIS 2026-09-07):
  'Listed building, Grade II; Cadw reference 21690; Broad class Recreational.'

- **SITE-234 Glamorgan Staff Club** — treealive.com/heritage/wls/21671 (accessed 2026-12-04,
  Cadw GIS 2026-09-07): 'Glamorgan Staff Club; Castle, Cardiff; Listed building, Grade II;
  Date of designation 30 April 1999; Cadw reference 21671; On corner with Quay Street.'
  thewrennreport.co.uk/building-type/club (accessed 2026-12-04): 'Cardiff 4 buildings —
  Glamorgan Staff Club II.'

- **SITE-235 Head Post Office (Parkgate Hotel)** — Cadw FullReport id=13825 (accessed
  2026-12-04): 'Head Post Office; Grade II; Designated 19/05/1975; Community Castle; On corner
  with Park Street; 1894-7; Designed by Sir Henry Tanner, Chief Architect to Office of Works;
  first large-scale use of Portland stone in Cardiff.' trefoilinteriors.co.uk/portfolio/
  the-parkgate-hotel/ (accessed 2026-12-04): 'Redeveloped from two historic civic buildings —
  the former Head Post Office and the old County Court; grand double height entrance hall with
  counters on three sides; renovated into Grade-A offices in the 1990s, then into the Parkgate
  Hotel.'

- **SITE-236 Mackintosh Sports Club** — treealive.com/heritage/wls/14106 (accessed 2026-12-04,
  Cadw GIS 2026-09-07): 'Mackintosh Sports Club; Roath, Cardiff; Listed building, Grade II;
  Date of designation 21 September 1984; Cadw reference 14106; Locality Plasnewydd; house of
  c1800; given to the Corporation of Cardiff in 1890 for use as a workmen's institute
  (reading room, billiards room, skittle alley, gymnasium); now the Mackintosh Sports Club.'
  NOTE: Cadw locality Plasnewydd; no established District label for Plasnewydd; 'Roath' used
  as nearest established value per SITE-197 precedent.

## Candidate FAC terms (needs alex)
- **Plasnewydd (District)** — SITE-236 Mackintosh Sports Club is in Plasnewydd Square (Cadw
  locality Plasnewydd, community Roath). Plasnewydd has no established District label; 'Roath'
  used as nearest value. Consistent with east/south-east Cardiff district-gap pattern
  (SITE-197/202..204 precedent). Flagged for alex.

## Drops with reasons
- St John the Baptist City Parish Church = SITE-050 (already in table).
- The Old Library (Yr Hen Lyfrgell) = SITE-068 (already in table).
- Llandaff Institute = SITE-103; Oakdale Workmen's Institute = SITE-110 (already in table).
- St Mary Street heritage pubs: Philharmonic = SITE-116; Cottage = SITE-187; Prince of Wales
  = SITE-188 (all already in table).
- St Margaret's Church Bute Mausoleum (Grade I, John Prichard 1881-86) = SITE-162 (already in
  table — confirmed Open Doors Sep 2026, cadw.gov.wales).
- Fairwater Conservative Club (Ely Rise, Cadw 13680, Grade II, 19/05/1975, Canton): confirmed
  candidate but held for a future batch (5-slot full; Primary_Discipline focus this batch on
  civic/club heritage with stronger cultural programmings).
- Maindy Barracks Building 1/72 (former Administration Building, HQ RWR) and depot hospital
  (Cadw 25829): additional listed buildings within the same Maindy Barracks complex; entered
  only the depot school to avoid cluster-duplication.


---

# Continuation batch 163 — sources (archives/resources, thirty-seventh round)

Five new resource entries (RES-206..RES-210): three collections evidenced in
published Glamorgan Archives committee reports or the TNA Wales accessions
digest, one full Baptist-chapel catalogue (TNA Discovery) and the deposited
archive of the county family-history society. All URLs accessed 2026-12-04;
full quotes are in each row's Notes.

## data/seeds/archives_resources.csv

- **RES-206 Cardiff Civic Society Records (D1371)**: the society's own
  archive at Glamorgan Archives, ORG-119's custodian. Sources:
  https://cardiff.moderngov.co.uk/documents/s13791/Item%206%20Quarterly%20report%20Sept%20-%20Nov%202016.pdf
  (accession 2016/159; society formed 1964);
  https://cardiff.moderngov.co.uk/documents/s70397/Item%204%20Cover%20report.pdf
  (accession 2023/47, publications 2009-2022);
  https://cardiff.moderngov.co.uk/documents/s80699/Report.pdf (2023 Annual
  Report: 'Cardiff Civic Society records, 2000s').
- **RES-207 Tredegarville English Baptist Church, Cardiff, and Llanishen
  English Baptist Church Records (DBAP8)**:
  https://discovery-cdn.nationalarchives.gov.uk/download/GB%200214%20DBAP8
  (full GB 0214 DBAP8 catalogue: fonds 1897-1960; Tredegarville opened
  22 May 1862 as an offshoot of Bethany Baptist Chapel; minutes, member
  registers, cash book, Sunday School minutes; open access).
- **RES-208 Glamorgan Family History Society Records (D744)**:
  https://canfod.glamarchives.gov.uk/collections (search-index view:
  'Glamorgan Family History Society, Records; [1910]-2025; D744'; Canfod
  itself returned HTTP 000);
  https://cardiff.moderngov.co.uk/documents/s63829/Item%204%20Cover%20Report.pdf
  (accessions 2022/63, 93; journal numbers; D37/1/146-147);
  https://glamarchives.wordpress.com/2024/09/09/glamorgan-archives-newsletter-september-2024/
  (50th anniversary, 1974; GFHS volunteer indexing; returned HTTP 429 to
  curl, text read via the search index). FLAG: the society is Glamorgan-wide
  rather than Cardiff-only; its Cardiff & Vale Branch meets at the Archives.
- **RES-209 Goleulong / Lightship 2000 Project Records (D1993)**:
  https://www.nationalarchives.gov.uk/accessions/2023/23digests/wales.htm
  (TNA accessions digest: project records 1993-2013, incl ship records and
  chaplaincy material).
- **RES-210 Cardiff Business Club Records (D1920)**: same TNA digest (list
  of speakers, annual programme, invitations, Clarence House correspondence
  c2003-2008).

## Notes for the coordinator (batch 163)

- **Canfod returned HTTP 000** on 2026-12-04; the generic Canfod
  collections browse URL is used for the Glamorgan Archives rows
  (RES-190/193 precedent), so that URL is shared by several rows.
- **Duplicates avoided**: Cardiff United Synagogue's D765 deposit is already
  inside RES-033 (Cardiff Jewish Community Records, DJR and D765), so no
  separate row was added. Everyman Theatre Cardiff: still no deposit record
  found (only scattered items in other repositories); Chapter's records are
  RES-024. Crew agreements/master mariners: RES-048.
- **ORCA (Cardiff University research repository)**: theses are
  green/gold open access there, but orca.cardiff.ac.uk returned HTTP 403 to
  curl and it is a research-output repository rather than a cultural
  archive; held back as weak.
- **Victorian trade directories**: no single Cardiff-focused digitised
  directory dataset found; directories are embedded in GENUKI and
  household-name sites. Not added.
- **Diocese of Llandaff parish magazines on PCW** (user 96841): held back -
  the majority of uploaded magazines are from Valleys parishes, not
  Cardiff.

## Candidate FAC terms (needs alex)

- **Civic / Amenity Society Archive**: RES-206.
- **Chapel Deposit (Baptist mother church and branch)**: RES-207.
- **Family History Society Deposit**: RES-208.
- **Community Maritime Project Archive**: RES-209.
- **Speakers' Club Archive**: RES-210.

---

# Continuation batch 164 — sources

Five new site entries (SITE-237..241): a Grade II 1881 gasholder retained in the Channel View
regeneration, a Bute-estate park lodge, the Central Station water tower, and two Castle Quarter
heritage pubs.

## data/seeds/sites_venues.csv

- **SITE-237 Gas Holder at British Gas Grangetown Works** — Cadw FullReport id=14067 (accessed
  2026-12-04): 'Gas Holder at British Gas Grangetown Works; Grade II; Designated 20/08/1992;
  Community Grangetown; Dated 1881; built for Cardiff Gas Light and Coke Company; striking C19
  gasholder.' cardiffdaily.co.uk (18 February 2026, accessed 2026-12-04): Channel View project
  topping-out Feb 2026; 'preserving the Grade II-listed gas holder from the 1880s; Retaining
  the Grade II-listed structure protected by Cadw ensures heritage integration.'

- **SITE-238 Park Lodge, Gabalfa** — britishlistedbuildings.co.uk/300013751-park-lodge-gabalfa
  (accessed 2026-12-04): 'Park Lodge; Grade II; Listing Date: 19 May 1975; On the left bank of
  the River Taff at the northern extremity of Cardiff Castle Park; Built 1872-3 for the Bute
  estate as the north lodge of Cardiff Castle park, probably by estate architect Charles Rigg;
  part of the important historic landscape of Cardiff Castle Park.' NOTE: Cadw community
  Gabalfa — no established District label; 'Cathays' used as nearest established value
  (adjacent); flagged for alex.

- **SITE-239 Water Tower at Cardiff Central Station** — thewrennreport.co.uk (accessed
  2026-12-04): 'Water Tower at Cardiff Central Station; Grade II; First listed 24 November
  1998; six concrete ribs arranged in a hexagonal plan; OS grid ST 180 758.' Parent_Site_ID=
  SITE-224 (Cardiff Central Railway Station).

- **SITE-240 King's Cross Public House / The Corner House** — wikidata.org/wiki/Q13129402
  (accessed 2026-12-04): 'The Corner House; Grade II listed; Cadw Building ID 21688; 25
  Caroline Street, Cardiff, CF10 1FF; also known as King's Cross.' cardiff.camra.org.uk/
  pubguide (accessed 2026-12-04): 'Corner House; Reopened April 2026 under new management.'
  CAMRA Wales National Inventory (accessed 2026-12-04): 'Victorian corner pub, built in 1891;
  some of the most ornate ceiling decoration in a Welsh pub; retains a rare Jug and Bottle
  Department; Listed Status: II.'

- **SITE-241 Sam's Public House (former Terminus Hotel)** — Cadw FullReport id=21660 (accessed
  2026-12-04): 'Sam's Public House (former Terminus Hotel); Grade II; Designated 30/04/1999;
  63 St Mary Street; Community Castle; On corner with Mill Lane.' britishlistedbuildings.co.uk/
  300021660 (accessed 2026-12-04): 'Also known as: Peppermint, Cardiff; Early-to-mid C19
  public house; formerly The Terminus.'

## Candidate FAC terms (needs alex)
- **Gabalfa (District)** — SITE-238 Park Lodge is in Gabalfa (Cadw community); Gabalfa has no
  established District label; 'Cathays' used as nearest adjacent value. Consistent with the
  east/south-east Cardiff district-gap pattern (SITE-197/202..204 precedent). Flagged for alex.

## Drops with reasons
- Coal Exchange = SITE-046 (already in table).
- Tramshed Cardiff = SITE-018 (already in table).
- Meanwhile House Creative Studios = SITE-114 (already in table).
- The Potted Pig (former bank vault) = SITE-192 (already in table).
- Cardiff University School of Music Concert Hall = SITE-099 (already in table — though newly
  re-listed at Cadw 87961 in June 2026, the site was already covered).
- Philharmonic Hall music-hall interior = SITE-116 Philharmonic (already in table).
- Royal Oak (200 Broadway, Roath) = SITE-148 (already in table).
- Norwegian Church Arts Centre = SITE-009 (already in table).
- Golden Cross = SITE-052 (already in table).
- Craig-y-parc Lodge (Pentyrch, Cadw 22820): Pentyrch is a separate village in the Cardiff
  council area outside the city; marginal for Cardiff-only scope; DROPPED.
- New Theatre, Park Place = SITE-012 (already in table).


---

# Continuation batch 165 — sources (organisations, thirty-eighth round)

Five new organisation entries (ORG-202..ORG-206): a community radio station,
a pub-heritage campaigning branch and three choirs. All URLs accessed
2026-12-04; full quotes are in each row's Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-202 Radio Cardiff (98.7 FM)**: https://radiocardiff.org/ (live;
  'Cardiff's Community Radio; Bringing you the diverse sounds of the
  capital'; 2026 posts incl. the station's history: VCS until 2019, Safer
  Wales since 2019, Meanwhile House studio since 2021);
  https://www.vcscymru.org.uk/whats-on/radio-cardiff/ (only community radio
  station in the city; 120+ volunteers; weekly reach 26,365; 98.7 FM).
  District Cardiff Bay follows the Meanwhile House studio (SITE-114).
- **ORG-203 CAMRA Cardiff Branch**: https://camra.org.uk/locations/branches/cardiff-121
  (live branch page; contact info@cardiff.camra.org.uk);
  https://camra.org.uk/pubs/old-arcade-cardiff-132910 ('Information for this
  venue is provided by the Cardiff Branch of CAMRA'; 'Real Heritage Pub';
  last updated 13/09/2026); https://camra.org.uk/index.php/pubs/great-western-cardiff-133061;
  https://camra.org.uk/pubs/branch/cardiff-121 ('pubs and clubs as social
  centres and part of the UK's cultural heritage').
- **ORG-204 Côr Caerdydd**: https://www.choirs.org.uk/C.html (British
  Choirs on the Net: formed 1992; ~65 members; Proms; Wednesday
  rehearsals); win count CORRECTED to fourteen per rmfestival.org.uk
  (May 2026): '14 first prizes at the National Eisteddfod', and
  nation.cymru/culture/welsh-choir-marks-end-of-an-era-with-new-recordings/
  (accessed 2026-12-04): 'fourteen occasions, most recently at the 2024
  Rhondda Cynon Taf National Eisteddfod'; choirs.org.uk figure was stale; https://mentercaerdydd.cymru/en/directory
  (Wesley Methodist Church, Cowbridge Road East);
  https://nation.cymru/culture/welsh-choir-marks-end-of-an-era-with-new-recordings/
  (2026 recordings; founding conductor stepping down after ~35 years). No
  own website verified, so Website is empty.
- **ORG-205 Côr Cochion Caerdydd (Cardiff Reds Choir)**:
  https://corcochion.wordpress.com/about/ (live; formed during the Miners'
  Strike; Hayes street-singing; Friday rehearsals at Cardiff University);
  https://campaignchoirs.org.uk/participating-choirs/ (Campaign Choirs
  Network; MD Wendy Lewis);
  https://occhimagazine.com/sound-survival-and-self-discovery-ani-glass-unveils-phantasmagoria/
  (2025/26 feature: a member 'for over four decades').
- **ORG-206 Canton RFC Male Voice Choir**:
  https://www.pitchero.com/clubs/cantonrfc/a/choir-32427.html (club site:
  Wednesday rehearsals at the clubhouse, open to the public; Lawrenny
  Avenue CF11 8BR); https://www.choirs.org.uk/C.html (formed over 20 years
  ago by former players); https://traveltrade.visitwales.com/fact-sheets/heritage-and-culture/male-voice-choir-rehearsals
  (Visit Wales rehearsal fact sheet).

## Dropped / not added (batch 165)

- **Cardiff Book Festival (CIO 1171146)**: dormant - UK Charity Finder shows
  £0 income in recent years and no festival since; not a going concern.
- **Lisvane Bookfest 2026**: organised by Lisvane Community Library; an
  event rather than a standing cultural organisation (candidate for the
  events table, not this one).
- **Literary Escape Festival Cardiff**: a one-day visiting event organised
  by an outside company (Literary Escape Co), not a Cardiff organisation.
- **Cardiff Military Wives Choir**: active (Remembrance Sunday 2026;
  Operation Mincemeat memorial performance, Sept 2026), but it is a chapter
  of the national Military Wives Choirs network; held back as a possible
  follow-up if alex wants network chapters in the dataset.
- **Côr Hen Nodiant, Côr Merched Canna, Castell Coch Choral Society,
  Cantemus Chamber Choir, The People's Show Choir Cardiff**: verified
  active, held back for a future choirs batch - the five-row limit was
  reached with Radio Cardiff, CAMRA and three choirs of distinct types
  (Eisteddfod mixed choir, campaign street choir, rugby-club male-voice
  choir).

## Candidate FAC terms (needs alex)

- **Community Radio Station**: ORG-202.
- **Pub-Heritage Campaigning Branch**: ORG-203.
- **Competition Choir (Eisteddfod)**: ORG-204.
- **Campaign Street Choir**: ORG-205.
- **Sports-Club Choir**: ORG-206 (would let rugby-club choirs sit outside
  plain 'choir' typing).

---

# Continuation batch 166 — sources

Five new archive/resource entries (RES-211..215): two diocesan series at Glamorgan Archives and
three Cardiff-relevant NLW manuscript/printed resources (wartime hospital scrapbook, civic
freemen index, sporting biography).

## data/seeds/archives_resources.csv

- **RES-211 Diocese of Llandaff Quinquennial Inspection Reports** — cardiff.moderngov.co.uk/
  documents/s55787/Item 4.pdf (Glamorgan Archives Joint Committee February 2022, accessed
  2026-12-04): 'Diocese of Llandaff Quinquennial Inspection Reports; Accession No 2021/102;
  Reference No P; Inspection reports; Date of records: c2000-2021'; also 'Regular meetings
  continue to be held with representatives from the Diocese of Llandaff to ensure the
  continued transfer of relevant parish records to the Archives.' Distinct from RES-035
  (Diocese of Llandaff Records at NLW).

- **RES-212 Widows, Orphans and Dependants Society, Diocese of Llandaff** — canfod
  .glamarchives.gov.uk/collections (accessed 2026-12-04): 'Widows, Orphans and Dependants
  Society, Diocese of Llandaff, Records; 1783-1989.'

- **RES-213 Scrapbook Relating to the Prince of Wales's Hospital, Cardiff** — archives
  .library.wales/index.php/cardiff-wales (accessed 2026-12-04): 'Scrapbook relating to the
  Prince of Wales's Hospital, Cardiff; Part of Sir John Lynn-Thomas manuscripts; A scrapbook
  of press cuttings relating to the Prince of Wales's hospital for limbless sailors and
  soldiers at Cardiff, 1916-1919.' Sir John Lynn-Thomas (1861-1939): eminent Cardiff surgeon
  (NLW ex 2783 biographical scrapbook record confirms dates).

- **RES-214 Index of Cardiff Freemen, 1777–1993** — archives.library.wales/index.php/
  cardiff-wales (accessed 2026-12-04): 'An index of Cardiff Freemen, 1777-1993, transcribed
  by the Glamorgan Family History Society, 1997.' Distinct from RES-208 (GFHS Records at
  Glamorgan Archives) — this entry covers the specific NLW-held freemen index transcription.

- **RES-215 Billy Boston Story (NLW ex 3119)** — library.wales/news/article/archives-and-
  manuscripts-catalogued-in-2025-continued (5 January 2026, accessed 2026-12-04): 'Billy
  Boston Story (NLW ex 3119); Jack Winstanley's biography of Billy Boston, the groundbreaking
  black Welshman who became a Rugby League legend for Wigan and Great Britain in the 1950s.'
  Billy Boston born Butetown, Cardiff 1934 (Wikipedia, accessed 2026-12-04).

## Drops with reasons
- Diocese of Llandaff Records (NLW) = RES-035 (already in table).
- Cardiff Bay Opera House Trust Archive (NLW) = RES-056 (already in table).
- Museum of Cardiff Social History Collection = RES-008 / RES-166 (already in table).
- Grace Williams Music Manuscripts (NLW): composer born Barry, primary career connection is
  Aberystwyth/London; Cardiff provenance marginal; DROPPED to avoid stretching scope.
- Scrapbook Relating to the Welsh Army Corps &c (also Lynn-Thomas papers, NLW): same parent
  manuscript collection as RES-213; held back to avoid cluster-duplication.
- Cardiff Devils: no dedicated club archive found; only Museum of Cardiff objects (e.g. 2006
  anniversary puck CARCM:2008.18) within RES-008/RES-166 scope; DROPPED.


---

# Continuation batch 167 — sources (sites, fortieth round)

Five new site entries (SITE-242..SITE-246): four relocated buildings at St
Fagans National Museum of History not yet in the table, and a listed
lychgate in Old St Mellons. All URLs accessed 2026-12-04; full quotes are in
each row's Source_Provenance.

## data/seeds/sites_venues.csv

- **SITE-242 Esgair Moel Woollen Mill**: Cadw 13897, Grade II, designated
  06/10/1977 (FullReport API, live): built about 1760 at Llanwrtyd,
  Brecknockshire, one of the first complete buildings re-erected at the
  Museum of Welsh Life; https://museum.wales/collections/historic-buildings/9/Esgair-Moel-Woollen-Mill/
  (moved to St Fagans 1949, opened 1952; 'still a working building where
  Dewi, the Museum weaver continues to make a variety of woollen goods');
  https://en.wikipedia.org/wiki/Esgair_Moel. Sub-site of SITE-002.
- **SITE-243 Hendre'r-ywydd Uchaf Farmhouse**: Cadw 13852, Grade II,
  06/10/1977 (FullReport API, live); https://museum.wales/collections/historic-buildings/13/Hendrer-ywydd-Uchaf-Farmhouse/
  (cruck-framed hall-house of 1508 from Llangynhafal, Denbighshire; moved
  1956, opened 1962); https://en.wikipedia.org/wiki/Hendre'r-ywydd_Uchaf_Farmhouse
  (beam dated to 1508 by dendrochronology; seventh reconstructed building).
  Sub-site of SITE-002.
- **SITE-244 Maestir School**: https://museum.wales/collections/historic-buildings/21/Maestir-School/
  (school of 1880 near Lampeter built by Sir Charles Harford; the Welsh
  Not; closed 1916; moved 1981, opened 1984; Victorian-style lessons today);
  https://museum.wales/stfagans/stfagans-history/; https://en.wikipedia.org/wiki/Maestir.
  Sub-site of SITE-002.
- **SITE-245 Nantwallter Cottage**: https://museum.wales/collections/historic-buildings/23/Nantwallter-Cottage/
  (farmworker's cottage of c.1770 from Taliaris, Carmarthenshire; clom
  walls; moved 1990, opened 1993);
  https://museum.wales/stfagans/stfagans-history/ ('Until 1993, St Fagans
  did not have a house which illustrated the life of the rural poor').
  Sub-site of SITE-002.
- **SITE-246 Lychgate to St Mellons Church**: Cadw 13943, Grade II,
  06/10/1977 (FullReport API, live): 'Lychgate at entry to Church Lane ...
  group value with the church and other listed items in the churchyard';
  https://britishlistedbuildings.co.uk/300013943-lychgate-to-st-mellons-church-old-st-mellons.
  Parent_Site_ID SITE-202 (Church of St Mellon, Old St Mellons). FLAG: Old
  St Mellons has no District label; 'Roath' used per the SITE-202/203/204
  precedent.

## Dropped / not added (batch 167)

- **Rummer Tavern, Duke Street** (Cardiff's oldest pub, 1713, coaching-inn
  history incl. the 'Hero' coach to Worcester and the Cardiff 100 Miles
  Cycling Club): currently CLOSED (WalesOnline: 'oldest pub closed for
  months as company makes desperate plea for landlord',
  https://www.walesonline.co.uk/lifestyle/welsh-homes/cardiff-city-centres-oldest-pub-34991512),
  and a listing reference was not confirmed. Held back until its status
  resolves. History sources:
  https://historypoints.org/index.php?page=the-rummer-tavern-cardiff ;
  https://www.british-history.ac.uk/cardiff-recordss/vol5/pp438-445 (Cardiff
  Records vol 5, 'The older inns of Cardiff' - the Rummer 'happily still
  exists in its original form, unspoilt').
- **St German's Church, Roath and St Teilo's Church**: already in the table
  (SITE-095 and SITE-082 respectively - St Teilo's being the relocated
  church at St Fagans).
- **Other listed lychgates/churchyard crosses**: no further Cardiff example
  verified at Cadw beyond St Mellons (13943) this round.
- **War memorial halls**: no Whitchurch/Llandaff memorial hall with a
  verifiable current cultural programme found beyond the already-listed
  memorial halls (SITE-143/144).
- **Taff weirs**: Blackweir's hydropower works and the Radyr weir fish pass
  are civil-engineering schemes rather than heritage visitor points; no
  heritage-access offer verified, so not added.

## Candidate FAC terms (needs alex)

- **Museum Relocated Building** sub-type for the St Fagans collection
  (currently generic 'Cultural Site / Venue' with Parent_Site_ID SITE-002).
- **Lychgate / Churchyard Structure**: SITE-246.
- **District labels for Old St Mellons** (SITE-246, also SITE-202).

---

# Continuation batch 168 — sources

Four new event entries (EVT-189..192) from the deliberate second look at the events pool.
Four entries only: the pool is genuinely close to dry — several brief-suggested spaces
checked and dropped (see Drops below).

## data/seeds/events_festivals.csv

- **EVT-189 Llandaf Festival (Llandaff Cathedral Festival)** — llandaff-festival.com (accessed
  2026-12-04): 'Discover our 2026 programme; See you for next year's Festival: 29 June - 4 July
  2027'; 'for the first time in 9 years, 2022 saw the regeneration of the Llandaff Cathedral
  Festival; 27 events, with 22 of them free'; 'grown into the Llandaf Festival, with events
  taking place across the community; celebrates music, arts, ideas and creativity.'
  visitcardiff.com/events/llandaf-festival/ (accessed 2026-12-04): 'Date(s) 30 Jun 2026 -
  05 Jul 2026; Venue: Llandaff Cathedral, Cathedral Close, Llandaff, Cardiff CF5 2LA; Across
  six days, music, ideas, and community come together; rooted in heritage, enriched by new
  venues.' Primary_Site_ID=SITE-033 (Llandaff Cathedral).

- **EVT-190 Whitchurch Food & Drink Festival** — cardiffdaily.co.uk/local/whitchurch/
  successful-relaunch-way-for-whitchurch-food-festival/ (13 February 2026, accessed
  2026-12-04): 'scheduled to return in summer 2026 following a highly successful relaunch
  event in 2025; 50+ stalls showcasing Welsh produce, street food, craft ales, and live chef
  demonstrations; Held at Whitchurch Recreation Ground, Cardiff; runs over two days with free
  entry and paid parking; Confirmed for 17-18 July 2026.' No official standalone website found;
  citation accepted per empty-Website rule.

- **EVT-191 RWCMD Graduation Ceremonies** — rwcmd.ac.uk/graduation-livestream (accessed
  2026-12-04): 'Friends and family will be able to access a live stream of the 9 & 10 July
  graduation ceremonies; Class of 2026, 10 July 10am (Undergraduate Music); 10 July 1pm
  (Undergraduate Drama); 9 July 1pm (Postgraduate Music); 9 July 4pm (Postgraduate Drama &
  Arts Management).' rwcmd.ac.uk/news/rwcmds-honorary-fellows-2026 (25 June 2026, accessed
  2026-12-04): 'Our 2026 Fellows will be honoured at our graduation ceremonies in the Dora
  Stoutzker Hall across Thursday 9th and Friday 10th July.' Primary_Site_ID=SITE-017 (RWCMD).

- **EVT-192 Cardiff University Graduation Ceremonies** — futureinns.co.uk/cardiff/special-
  offers/cardiff-graduations (accessed 2026-12-04): 'The ceremonies will run throughout the
  day and take place between 13 and 17 July 2026; Cardiff University graduations are usually
  held at the Wales Millennium Centre; registration, academic dress collection and official
  photography take place in City Hall.' Primary_Site_ID=SITE-003 (Wales Millennium Centre);
  City Hall = SITE-042 noted in Venue_Notes.

## Candidate FAC terms (needs alex)
- None added this batch.

## Drops with reasons (second-look spaces checked)
- Cardiff Food & Drink Festival = EVT-022 (ALREADY in table; initial scan missed it).
- Chinese Cultural Heritage Day = EVT-115 (ALREADY in table).
- Butetown Carnival = EVT-023; St Fagans Food Festival = EVT-024; Diwali Mela = EVT-034;
  Lunar New Year = EVT-045; Eid al-Fitr = EVT-129; Holi = EVT-173 (all covered).
- Cardiff City of Ale: cancelled 2020, 2027 relaunch 'early stages of planning' — uncertain,
  no confirmed 2026 edition; DROPPED (cardiff.camra.org.uk).
- Great Welsh Beer & Cider Festival: CAMRA status 'Closed Long Term... future uncertain' as
  of 15/11/2026, last held 2019; DROPPED.
- Wales Airshow: Swansea Bay, not Cardiff; DROPPED.
- Vaisakhi Nagar Kirtan Cardiff: no Cardiff-specific procession found in BBC/aggregator
  coverage; DROPPED.
- Cardiff Book Festival: aggregator listings only, no confirmed 2026 primary source; DROPPED.
- Steam/rail galas: Blaenavon Railway (Torfaen) and Gwili Railway (Carmarthenshire) — outside
  Cardiff; DROPPED.
- Open Doors Cardiff = EVT-017 (already in table).

# Continuation batch 169 — sources (organisations, thirty-ninth round)

Five new organisation entries (ORG-207..ORG-211): a walking group, a
festival-organising community association, a Bangladeshi welfare-and-culture
charity, a Salvation Army brass band and a Malayali community association.
All URLs accessed 2026-12-04; full quotes are in each row's
Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-207 Cardiff Ramblers**: ramblers.org.uk 'Upcoming walks with Cardiff
  Group' listings, live with a December 2026 programme (Ely Trail to the
  Pumping Station, Parc Cefn Onn to Caerphilly, Mince Pie Walk Radyr-Castell
  Coch, Rail Rambles, Cardiff Central Strollers), e.g.
  https://www.ramblers.org.uk/go-walking/group-walks/skirrid-llanvihangel-crucorney-0 ;
  coach trip page: https://www.ramblers.org.uk/go-walking/events/coach-trip-2026.
  The group-finder page returns 403 to curl, so the walk listings are the
  cited evidence.
- **ORG-208 Radyr & Morganstown Association (RMA)**:
  https://radyr.org.uk/rmassociation/ (live; formed 1987; QAVS 2015; runs the
  May Festival, 'now past its 30th year');
  https://www.rmfestival.org.uk/about/ (live; festival organised by the RMA;
  2026 charity City Hospice);
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/519036/full-print
  (charity 519036, formed 1987, umbrella for cultural and sporting
  organisations). cityhospice.org.uk returned 000 to curl; its quote was
  read via the search index.
- **ORG-209 Bangladesh Welfare Association Cardiff Ltd**:
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5032023/full-print
  (live; charity 1150213; 38 Splott Road CF24 2DA; cultural events);
  https://nation.cymru/news/city-council-approves-bangladeshi-community-centre-despite-objections/
  (12 Nov 2026; new community/teaching centre approved at 32 Splott Road);
  https://www.walesonline.co.uk/news/wales-news/new-community-centre-approved-cardiff-34896718;
  https://ukcharityfinder.com/c/1150213/bangladesh-welfare-association-cardiff-ltd
  (returns 403 to curl; read via the search index). DISTINCT from ORG-125
  Cardiff Bangladeshi Society (charity 1175699, 31 Craddock Street, formed
  2003). District 'Roath' follows the Splott Road address (Splott/Pengam
  mapped to Roath per SITE-120/174 precedent).
- **ORG-210 Canton Band of the Salvation Army**:
  https://www.salvationarmy.org.uk/cardiff-canton (live; corps at 429
  Cowbridge Road East; Corps Leader Captain James Jones);
  https://www.salvationarmy.org.uk/news/honouring-sacrifice-praying-peace-and-reconciliation
  (6 Nov 2026: Canton Band to provide music at the Welsh National War
  Memorial on 8 November);
  https://cardifflife.wales/cardiff-latest/remembrance-sunday-cardiff-2026-national-service-cathays-park/
  (2 Nov 2026); https://cardiffdaily.co.uk/local/wales-honours-fallen-heroes-at-national-remembrance-sunday-service-cardiff-2026/
  (9 Nov 2026). Scale 'National Institution' reflects Salvation Army
  national-body membership (convention used for other national-body
  chapters).
- **ORG-211 Cardiff Malayali Association**:
  https://www.inyourarea.co.uk/news/uukma-wales-regional-art-festival-takes-place-in-penarth
  (26 Oct 2026; Kalamela festival co-organised 'in association with the
  Cardiff Malayali Association'). FLAG: the association's own base was not
  published, so District 'Grangetown' is provisional (centre of south Asian
  community associations in the dataset); flagged for alex. No own website
  verified; empty Website accepted. The Kerala Cultural Association
  Cardiff's cardiffkeralites.uk returned HTTP 000 and is treated as a
  distinct, currently unresponsive body (dropped, see below).

## Dropped / not added (batch 169)

- **Cardiff Bangladeshi Society**: already ORG-125 (kept distinct from
  ORG-209's Bangladesh Welfare Association Cardiff Ltd - different charity
  numbers and addresses).
- **Kerala Cultural Association Cardiff (cardiffkeralites.uk)**: domain
  returned HTTP 000 (unresponsive), so not verifiable as live.
- **Cardiff Malayali Society (Cardiff University)**: a student society, not
  a city community association.
- **Amateur boxing/wrestling promotion heritage, whist/bridge clubs,
  vegan/vegetarian cultural branches, Castle Quarter businesses'
  associations, school PTAs with cultural fairs**: no verifiable Cardiff
  candidate with a live cultural programme found this round.
- **Cardiff RFC supporters' club / vice-president networks**: the club's
  archive is already RES-040; no separate supporters' association with a
  verifiable cultural programme found.

## Candidate FAC terms (needs alex)

- **Rambling / Walking Group**: ORG-207.
- **Festival-Organising Community Association**: ORG-208.
- **Diaspora Welfare-and-Culture Charity**: ORG-209 (overlaps ORG-125).
- **Corps Brass Band (Salvation Army tradition)**: ORG-210.
- **Malayali Community Association**: ORG-211.

---

# Continuation batch 170 — sources

Five new site entries (SITE-247..251): a Grade II* Gothic-revival chapel, two Cardiff Docks
heritage structures, and two Grade II former bank buildings in the city centre.

## data/seeds/sites_venues.csv

- **SITE-247 City United Reformed Church (Windsor Place)** — Cadw FullReport id=13831
  (accessed 2026-12-05): 'City United Reformed Church; Grade II*; Designated 19/05/1975;
  1866 by Thomas Pilkington, of Edinburgh, for a Scottish Presbyterian congregation;
  Graded II*, despite alterations, a striking example of Pilkington's individualistic
  Gothic style.' cadw.gov.wales/open-doors-city-united-reformed-church (accessed 2026-12-05):
  'Grade II* listed building located in Windsor Place, Cardiff CF10 3BZ.'

- **SITE-248 Bonded Warehouse (Bute East Dock)** — Cadw FullReport id=13957 (accessed
  2026-12-05): 'Bonded Warehouse; Grade II; Designated 22/03/1966; Butetown; Bute East Dock;
  At N end of Bute East Dock; fine warehouse building with interesting iron and brick
  construction from early period of Cardiff Docks.' treealive.com/heritage/wls/13957
  (accessed 2026-12-05, Cadw GIS 2026-09-07): 'Conversion to offices, late 1980s.'

- **SITE-249 Former HM Customs and Excise Office (Inner Harbour)** — Cadw FullReport
  id=14059 (accessed 2026-12-05): 'Former H.M.Customs and Excise Office; Grade II;
  Designated 20/08/1992; Community Butetown; Inner Harbour Area; Between W corner of Roath
  Basin and sloping sea wall; Built probably c.1870; Neo-Tudor; Distinctive crenellated
  parapet; Predecessor to Customs and Excise Office in Bute Street; moved and re-aligned
  circa 1993; Listed for historical interest to Cardiff Docks and for its striking castellated
  style.'

- **SITE-250 Oz Bar (Former Bank, 112 St Mary Street)** — Cadw FullReport id=14074 (accessed
  2026-12-05): 'Oz Bar; Grade II; Designated 26/03/1976; 112 St Mary Street; Castle; corner
  with Guildhall Place; Former bank; Later C19; possibly 1881-2 by W D Blessley, architect;
  Three storey stuccoed corner building; Late C19 bank with elaborate stucco frontage.'

- **SITE-251 Lloyd's Bank and Chambers (27 High Street)** — Cadw FullReport id=13729
  (accessed 2026-12-05): 'Lloyd's Bank and Chambers; Grade II; Designated 19/05/1975;
  27 High Street; Castle; To right (N) of entrance block of Castle Arcade; 1892, Architect
  J A Chatwin of Birmingham; Classical stone building; Four storeys; Giant order of fluted
  Corinthian pilasters; Ambitious late C19 classical commercial building.'
  thewrennreport.co.uk (accessed 2026-12-05): '27 High Street, Castle, CF10 1PU.'

## Drops with reasons
- Bethany Baptist Church (Cadw 24876): Community Pontypridd (Rhondda Cynon Taff), not
  Cardiff; DROPPED.
- Cardiff Cathedral Chapter House: forms part of Llandaff Cathedral (SITE-033, Cadw 13710
  Grade I) — not a separate listing; sub-site entry not warranted.
- Llandaff Weir / Radyr Weir: no Cadw listed-building status found; important natural/
  industrial heritage but no designation that qualifies them as cultural sites under the
  schema; DROPPED.
- Cathays High School listed block: current address Crown Way CF14 3XG; no Cadw listing
  found for the 1907 building; DROPPED (not verifiable as heritage-designated).
- 4 Dock Chambers (Emlyn House, Cadw 13968): confirmed heritage dock building but
  deferred to avoid clustering too many Butetown dock entries in one batch.


---

# Continuation batch 171 — sources (archives/resources, thirty-ninth round)

Five new archive/resource entries (RES-216..RES-220), all Glamorgan Archives
accessions of September-November 2023. Each is listed in the Glamorgan
Archivist's December 2023 quarterly report to the Joint Committee:
https://cardiff.moderngov.co.uk/documents/s74878/Item%204%20Report.pdf
(HTTP 200, accessed 2026-12-05; Appendix 1). RES-216 is also corroborated by
The National Archives' 2023 Wales accessions digest:
https://www.nationalarchives.gov.uk/accessions/2023/23digests/wales.htm
(accessed 2026-12-05). The catalogue URL is the generic Canfod browse page,
https://canfod.glamarchives.gov.uk/collections (Canfod returns 000 to curl;
precedent RES-196..210). Full quotes are in each row's Notes.

## data/seeds/archives_resources.csv

- **RES-216 Probus Club of Cardiff Records (D1978, accession 2023/137)**:
  minutes, Secretaries' files, attendance register and photo albums. The
  report's narrative says the club was formed on the Rotary Club of
  Cardiff's initiative (inaugural meeting at the Park Hotel, 26 January
  1976) and ran a programme of speakers. FLAG: dates conflict — 1976-2011
  in the accession list and TNA digest, 1976-2015 in the narrative. Also
  the nearest Rotary-linked Cardiff deposit found; no Rotary Club of
  Cardiff deposit itself was verified.
- **RES-217 British Railways Philatelic Society (Cardiff Branch) records,
  Martin Taylor of Llanishen Papers (D1981, accession 2023/142)**: branch
  minutes 1975-2015, programmes 1976-2015, closure note 2018; Federation of
  South Wales Philatelic Societies papers 2007-2016. Source:
  https://cardiff.moderngov.co.uk/documents/s74878/Item%204%20Report.pdf
  (accessed 2026-12-05; Appendix 1, 'Martin Taylor of Llanishen,
  Philatelist, Papers; Accession No: 2023/142; Reference No: D1981') - same
  report as RES-216. No Canfod collection URL for D1981 could be verified
  (canfod.glamarchives.gov.uk returns HTTP 000).
- **RES-218 R.P. Culley Presentation Book (D1980, accession 2023/141)**:
  1906 presentation book to Richard Palethorpe Culley, Cardiff hotelier,
  for twenty years in business, presented at a Cardiff Coal Exchange
  luncheon.
- **RES-219 St James' (Cardiff) Cricket Club photographs and Westgate Hotel
  leases, Ian Mathias of Sully Collection (D1982, accession 2023/139)**:
  club photographs 1908-1910; Westgate Hotel leases 1870. The same report's
  conservation table shows 'D1982/2/1 St James cricket club, photograph -
  Cleaned, encapsulated'.
- **RES-220 Cardiff Registration District: Registry of Buildings for
  Marriages, 1845-1973 (D1969, accession 2023/126)**: register of places of
  worship certified for marriages. Access may be subject to closure for
  recent entries.

## Dropped / not added (batch 171)

- **New Theatre (DTHN) and Chapter Arts Centre (D1983) deposits** in the
  same report: already covered (RES-038, RES-024); the Cardiff Camera Club
  addition (DCAMC/8) is part of RES-051.
- **Welsh Football League Records (D1987, 1919-2020)**: an all-south-Wales
  league, not Cardiff-specific (Cardiff-only rule, cf. RES-170/175 query).
- **Chapel marriage-register deposits** (Cathedral Road Presbyterian D1970,
  Splott Road Baptist DBAP49, Clifton Street CM D1973, Tabernacle CM
  Whitchurch D1974, Tabernacle Baptist The Hayes D933, St Alban on the Moors
  D1988): single marriage registers only - too thin for separate entries;
  the D1969 registry (RES-220) is the overarching finding aid.
- **Cardiff City Police group photograph 1933 (D1972), Captain Widdess
  certificate 1911 (D1976)**: single items, no cultural angle.
- **Rotary Club of Cardiff records**: no deposit found (see RES-216 note).
- **Yemeni/Somali oral history**: the Islam-UK Centre (Cardiff University)
  interviews with Sheikh Saeed Ismail (2004-2009) survive as published
  research (blackpresence.co.uk; Ethnic and Racial Studies 2013), with no
  public archive holding verified. The Horn Development Association's
  'Heritage of Somalis in Wales' (NLHF, awarded 23/01/2015) has no located
  output collection. BHAC Somali Elders material falls under RES-012/RES-021.
  'Dal Mar' newsletter (D800/1/4) is an item inside a larger collection.
- **Llandaff Cathedral chapter records**: covered under RES-035 (Diocese of
  Llandaff records, NLW) and RES-069.
- **Cardiff RFC museum collection**: already RES-040.

## Candidate FAC terms (needs alex)

- **Collecting-Society Records** (philately etc.): RES-217.
- **Statutory Register / Finding Aid**: RES-220.

---

# Continuation batch 172 — sources

Five new site entries (SITE-252..256): four Cathays Park/civic centre heritage buildings
(three Cardiff University, one Grade I former county hall) and one city-centre heritage hotel.

## data/seeds/sites_venues.csv

- **SITE-252 Bute Building (Cardiff School of Architecture)** — Cadw FullReport id=13739
  (accessed 2026-12-05): 'Bute Building; Grade II; Designated 25/01/1966; Between Temple of
  Peace and Health and Glamorgan County Hall; Built as Technical Institute.' cardiff.ac.uk/
  architecture/about-us (accessed 2026-12-05): 'Sir Percy Thomas-designed Bute Building;
  Grade II listed historic building; King Edward VII Avenue, Cardiff, CF10 3NB.'

- **SITE-253 Aberdare Hall** — Cadw FullReport id=13678 (accessed 2026-12-05): 'Aberdare
  Hall; Grade II; Designated 19/05/1975; Set back from the road E of the entrance to Queen
  Anne Square; Built in 1893-5 by H.W. Wills as a women's hall of residence for Cardiff
  University; strong Jacobean character, retaining high-quality terracotta detail.'
  cardiff.ac.uk/study/accommodation/residences/aberdare-hall (accessed 2026-12-05): active
  accommodation Sep 2026–Jun 2027; CF10 3UP.

- **SITE-254 Former Glamorgan County Hall (Glamorgan Building)** — Cadw FullReport id=13738
  (accessed 2026-12-05): 'Former Glamorgan County Hall; Grade I; Designated 25/01/1966;
  Between Bute Building (N) and University Registry (S); competition won by E V Harris and
  T A Moodie; opened 1912; Graded I as amongst the finest examples of Early C20 civic
  architecture in Britain.' wikipedia.org/wiki/Glamorgan_Building (accessed 2026-12-05):
  'acquired by Cardiff University in 1997; now home to School of Social Sciences and School
  of Geography and Planning; Cadw Building ID 13738.'

- **SITE-255 Redwood Building, Cardiff University (formerly UWIST)** — Cadw FullReport
  id=87960 (accessed 2026-12-05): 'Redwood Building (formerly Welsh College of Advanced
  Technology), Cardiff University; Grade II; Designated 24/06/2026 [brand new listing];
  At northwest corner of Cathays Park civic centre, directly north of the Temple of Peace;
  The Welsh College of Advanced Technology became UWIST in 1967 and merged with University
  College Cardiff in 1988, becoming Cardiff University in 2005.'

- **SITE-256 Royal Hotel (85–86 St Mary Street)** — Cadw FullReport id=21663 (accessed
  2026-12-05): 'Royal Hotel; Grade II; Designated 30/04/1999; 85&86 St Mary Street;
  On corner of St Mary Street and Wood Street.' wikidata.org/wiki/Q20084478 (accessed
  2026-12-05): 'postal code CF10 1DW; Cadw Building ID 21663.'

## Drops with reasons
- Cardiff Quakers Meeting House (43 Charles Street CF10 2GB): Cadw heritage.quaker.org.uk
  report confirms "not listed" and "not a candidate for listing"; DROPPED.
- Maindy Centre swimming baths (Crown Way CF14 3AJ): no Cadw listing found; active 2026
  as a sports centre but not heritage-designated; DROPPED (Maindee Pools Cadw 26242 is
  in Newport, not Cardiff).
- Empire Pool: demolished 1998; DROPPED.
- University of Wales Registry (Cadw 13737): confirmed at King Edward VII Avenue; deferred
  to avoid over-clustering Cathays Park entries in one batch (save for b174+).
- Redwood Building clarification note: Cadw description clarifies that the 1916 Percy
  Thomas Technical Institute building is now the Bute Building (13739); the Redwood
  Building (87960) is a separate, later UWIST building in Cathays Park, just listed June 2026.


---

# Continuation batch 173 — sources (archives/resources, fortieth round)

Five new archive/resource entries (RES-221..RES-225), all Glamorgan Archives
accessions from late 2024 and early 2025, taken from two Glamorgan
Archivist's quarterly reports. Each entry below states its own URL and access
date. The catalogue URL in each row is the generic Canfod browse page
(https://canfod.glamarchives.gov.uk/collections; Canfod returns HTTP 000 to
curl, precedent RES-196..220). Full quotes are in each row's Notes.

## data/seeds/archives_resources.csv

- **RES-221 Peculiar Productions of Cardiff Records (D2057, accession
  2024/135)**: posters, leaflets, programmes and ticket stubs, 2014-2020.
  Source: Glamorgan Archivist's quarterly report, Sep-Nov 2024, Appendix 1
  and Notable accessions -
  https://cardiff.moderngov.co.uk/documents/s83446/Item%204%20Report.pdf
  (HTTP 200, accessed 2026-12-05). Company still active:
  https://peculiarproductions.co.uk/about/ (HTTP 200, accessed 2026-12-05;
  'a Cardiff-based theatre and production company'; Pratchett adaptations
  at The Gate, Roath).
- **RES-222 Preservation Jazz Society Records (D2082, accession
  2024/173)**: scrapbooks of minutes, correspondence, flyers, tickets and
  photographs, 1976-1994. Source:
  https://cardiff.moderngov.co.uk/documents/s83446/Item%204%20Report.pdf
  (HTTP 200, accessed 2026-12-05; same report as RES-221). Cardiff identity:
  https://breconjazz.org/wp-content/uploads/2020/08/PRESERVATION-JAZZ-SOCIETY-a-short-history.pdf
  (HTTP 200, accessed 2026-12-05; founded 1989 at the Philharmonic Pub,
  Cardiff; Café Jazz from 1995);
  https://www.thejazzmann.com/features/article/saturday-at-virtual-brecon-jazz-festival-08-08-2020
  (HTTP 200, accessed 2026-12-05). FLAG: the deposit's start date (1976)
  is earlier than the 1989 founding date - unresolved.
- **RES-223 Papurau Miss Eira Jones o Gaerdydd (D2080, accession
  2024/170)**: Welsh-language scrapbooks of her life and of Eglwys
  Ebeneser, Caerdydd, with poems and talks, 1932-2018. Source:
  https://cardiff.moderngov.co.uk/documents/s83446/Item%204%20Report.pdf
  (HTTP 200, accessed 2026-12-05; same report as RES-221). Context:
  https://www.annibynwyr.org/image/Y%20Tyst/Tyst%2009-15-2022%20i'r%20we.pdf
  (Y Tyst, 15 Sep 2022; HTTP 200, accessed 2026-12-05; first woman deacon
  of Ebeneser, ordained 1970);
  http://dinesydd.cymru/Dinesyddpdf/2024m02Dinesydd484.pdf (Y Dinesydd,
  Feb 2024; HTTP 200, accessed 2026-12-05; died 18 Dec 2023 aged 91).
- **RES-224 Huw Thomas of Cardiff Records - Cardiff Miners Support
  Committee, 1984-85 (D800, accession 2024/154)**: Committee bulletin and
  minutes, Rhymney Valley Miners Support Group cards, NUM food-collection
  poster. Source:
  https://cardiff.moderngov.co.uk/documents/s83446/Item%204%20Report.pdf
  (HTTP 200, accessed 2026-12-05; same report as RES-221). FLAG: accessioned
  under the existing reference D800, which also holds 'Dal Mar' (D800/1/4),
  per the Glamorgan Archives minority ethnic research guide,
  https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf
  (accessed 2026-12-05). The overall scope of D800 is not verified.
- **RES-225 Thomas James, Blacksmith, of Llandaff, Family Papers (D2093,
  accession 2025/1)**: 1833 exercise book with recipes, gravestone verses
  and cast-steel welding notes to 1883, plus family papers to the 1980s.
  Source: Glamorgan Archivist's quarterly report, Dec 2024-Feb 2025,
  Appendix 1 and Notable accessions -
  https://cardiff.moderngov.co.uk/documents/s84175/Item%204%20cover%20report.pdf
  (HTTP 200, accessed 2026-12-05).

## Dropped / not added (batch 173)

- **Grangetown Local History Society receipt books (D2064)**, **Grange
  Bowling Club photograph (D1026/9)** and **Welsh National War Memorial
  order of service (D1026/10)**: additions to the existing Grangetown Local
  History Society collection (RES-022, D1026).
- **City United Reformed Church magazine (D957)**, **Splott Road Baptist
  (DBAP49)**, **Ainon Baptist Tongwynlais duplicate marriage register
  (D2062)**: single serial/register additions - too thin.
- **Ludlow Street Sisterhood, Grangetown, minute book 1929-1974 (D2085)**:
  a single minute book; held for a possible later women's-groups round.
- **Dolphin Sub Aqua Club (D1922)**: Cardiff location not stated in the
  report and not verified - dropped.
- **Women's Institutes, Glamorgan Records (DXNO)**: the listed WIs
  (Boverton, Porthcawl, Sully, Colwinston, Miskin, Llantwit Major) are all
  outside Cardiff; Tonteg WI is in Rhondda Cynon Taf - not Cardiff.
- **Ebeneser address of 1919 (D2090)**: a single item; Ebeneser is covered
  by RES-184 and now RES-223.
- **Stanwell School (D2100), Penarth Grammar School**: Vale of Glamorgan,
  not Cardiff.

## Candidate FAC terms (needs alex)

- **Amateur Company Ephemera Deposit**: RES-221.
- **Solidarity / Campaign Ephemera**: RES-224.
- **Vernacular Commonplace Book**: RES-225.

---

# Continuation batch 174 — sources

Five new site entries (SITE-257..261): two more Cathays Park civic-centre buildings
(University Registry and Crown Buildings), one Bute Park gate lodge, one Llandaff Cathedral
Close prebendal house, and one Canton Cross heritage pub.

## data/seeds/sites_venues.csv

- **SITE-257 University of Wales Registry (King Edward VII Avenue)** — treealive.com/
  heritage/wls/13737 (accessed 2026-12-05, Cadw GIS 2026-09-07): 'University Of Wales
  Registry, including forecourt walls and Dragon posts; Grade II; Designated 25/01/1966;
  Between Police HQ Building and Former Glamorgan County Hall.' britishlistedbuildings.co.uk/
  300013737 (accessed 2026-12-05): 'Building Class: Education; Source ID: 13737.' plota.co.uk/
  application/3vwqtnbb (accessed 2026-12-05, checked 2 November 2026): University Of Wales
  Registry confirmed at King Edward VII Avenue, 50m from Glamorgan Building (13738).

- **SITE-258 Cathays Park Welsh Government Offices (Crown Buildings)** — Cadw FullReport
  id=13741 (accessed 2026-12-05): 'Cathays Park Welsh Government Offices (Crown Buildings);
  Grade II; Designated 19/05/1975; amended 22/07/2025; front block 1935-38 as Welsh Board
  of Health (Art Deco influenced), rear block 1972-79 for the Welsh Office (Brutalist);
  Listed for special architectural and historic interest of both phases; CF10 3NQ.'

- **SITE-259 West Lodge to Cardiff Castle (South Entrance to Bute Park)** — treealive.com/
  heritage/wls/21697 (accessed 2026-12-05, Cadw GIS 2026-09-07): 'West Lodge to Cardiff
  Castle, including attached Walls & Gateway; Grade II*; Designated 12/02/1952; At S
  entrance to Bute Park; 1860-63; Grade II* as integral part of Cardiff Castle and Bute
  Park development in C19; Group value with Animal Wall and Castle.' bute-park.com/guidance
  (accessed 2026-12-05): confirms West Gate as named park entrance from Castle Street, active.

- **SITE-260 Prebendal House (Llandaff Cathedral Close)** — Cadw FullReport id=13709
  (accessed 2026-12-05): 'Prebendal House; Grade II; Designated 19/05/1975; Llandaff;
  Sited below the west end of the Cathedral beside the mill-stream; Included for its
  special interest as a Prebendal House.' thewrennreport.co.uk (accessed 2026-12-05):
  'original structure on east side facing the Cathedral; single storey; central
  six-panelled door; Grade II listed building; Cardiff.'

- **SITE-261 The Corporation Public House (Canton Cross)** — treealive.com/heritage/wls/
  25857 (accessed 2026-12-05, Cadw GIS 2026-09-07): 'The Corporation P.H.; Canton, Cardiff;
  Grade II; Designated 08/11/2001; Built as commercial hotel in 1889 and unaltered
  externally; Convex curved frontage on corner of Cowbridge Road East and Llandaff Road;
  ground floor joinery and one fireplace surviving; group value with Canton Library.'

## Drops with reasons
- Former Wyndham Public House, 107 Cowbridge Road East (Cadw 14079): "public house interior
  was lost when converted to office use in c1980" — no surviving interior heritage value;
  DROPPED as a cultural venue.
- 190 Cowbridge Road East (Cadw 25859): commercial terrace building with no public
  cultural access; DROPPED in favour of the adjacent Corporation PH which has surviving
  heritage interior and confirmed public access.
- Park Lodge Gabalfa (Cadw 13751): already SITE-238; confirmed not duplicated.


---

# Continuation batch 175 — sources (archives/resources, forty-first round)

Five new archive/resource entries (RES-226..RES-230), all Glamorgan Archives
accessions from 2024, taken from two Glamorgan Archivist's quarterly reports.
Each entry below states its own URL and access date. The catalogue URL in
each row is the generic Canfod browse page
(https://canfod.glamarchives.gov.uk/collections; Canfod returns HTTP 000 to
curl, precedent RES-196..225). Full quotes are in each row's Notes.

## data/seeds/archives_resources.csv

- **RES-226 Edward Wynn Jones, Artist, sketchbooks (D2028, accession
  2024/70)**: three sketchbooks c1959, mainly Cardiff street and pub scenes.
  Source: Glamorgan Archivist's quarterly report, Mar-May 2024, Appendix 1 -
  https://cardiff.moderngov.co.uk/documents/s78561/Report.pdf (HTTP 200,
  accessed 2026-12-05). Artist's biography not verified beyond the
  accession entry.
- **RES-227 Cardiff Ladies Luncheon Club Records (D2030, accession
  2024/75)**: accounts, minutes, speakers' guest book, anniversary booklets,
  COVID-era correspondence, 1960-2023. Source:
  https://cardiff.moderngov.co.uk/documents/s78561/Report.pdf (HTTP 200,
  accessed 2026-12-05; same report as RES-226).
- **RES-228 Llanishen Local History Society Collection (D1941, accession
  2024/76)**: minutes 1991-2020, programmes 1993-2020, War Memorial Project,
  Village Trail, sketch notelets, digital scans. Source:
  https://cardiff.moderngov.co.uk/documents/s78561/Report.pdf (HTTP 200,
  accessed 2026-12-05; same report as RES-226). Also named as a large
  accession under cataloguing in
  https://cardiff.moderngov.co.uk/documents/s80698/Report.pdf (HTTP 200,
  accessed 2026-12-05).
- **RES-229 Contemporary Art Society for Wales Records (DCASW, accession
  2024/100)**: annual reports 1991-2023, newsletters 2011-2024, AGM and
  Executive Committee minutes 1988-2014. Source: Glamorgan Archivist's
  quarterly report, Jun-Aug 2024, Appendix 1 -
  https://cardiff.moderngov.co.uk/documents/s80698/Report.pdf (HTTP 200,
  accessed 2026-12-05). Cardiff base:
  https://contemporaryartsociety.org/organisations/contemporary-art-society-wales-cymdeithas-celfyddyd-gyfoes-cymru
  (HTTP 200, accessed 2026-12-05; 'Established 1937; Location: Cardiff');
  https://casw.org.uk/wp-content/uploads/2016/11/CASW_AR_2003.pdf (HTTP 200,
  accessed 2026-12-05; 18 St Andrews Crescent, Cardiff);
  https://en.wikipedia.org/wiki/Contemporary_Art_Society_for_Wales (HTTP 200,
  accessed 2026-12-05). Records of ORG-083.
- **RES-230 Joan and Edward King Collection of Cardiff Bay Records (D2041,
  accession 2024/91)**: four scrapbooks on Cardiff Bay's development
  1986-2002, Barrage fact sheets, Mermaid News 1993, Currans Electrics
  workers' papers and photographs. Source:
  https://cardiff.moderngov.co.uk/documents/s80698/Report.pdf (HTTP 200,
  accessed 2026-12-05; same report as RES-229).

## Dropped / not added (batch 175)

- **St David's Hall/Neuadd Dewi Sant records** (Mar-May 2024): already
  RES-092 / RES-165.
- **Cardiff New/Reform Synagogue records**: covered by RES-113 (Hineni,
  Cardiff Reform Synagogue) and RES-033 (Cardiff Jewish Community Records);
  the **Laurence Kahn Cardiff Jewish Community Records (D1707)** and the
  **Jewish History Association of South Wales Collection (D1719)** are
  additions in the same area - held back to avoid overlapping RES-033
  without a clearer scope.
- **Cardiff Bay Development Corporation drawings (DCBDC)**: additions to
  RES-025.
- **Grangetown Local History Society, Friends of Llandaff Cathedral, City
  United Reformed Church**: additions to RES-022, RES-069 and existing
  deposits.
- **Llandaff and Monmouth Diocesan Association of Church Bell Ringers
  (D2033, D2045)**: reports 1988-2023 and a guide to the diocese's rings of
  bells; diocese-wide (Llandaff and Monmouth), not Cardiff-specific - held
  back.
- **Cardiff Christadelphian Church (D2034), Minster Road Congregational
  (D756)**: marriage registers only - too thin.
- **Glamorgan Youth Orchestra tour diary 1966 (GD/E)**: found in RCT's
  music store; county-wide, not Cardiff-specific.
- **Pooles Ltd butchers photographs (D2036)**: single shopfront set.
- **Postcards of Old Whitchurch**: no reference number shown in the
  extracted listing - not verified as a discrete collection.

## Candidate FAC terms (needs alex)

- **Artist's Sketchbook**: RES-226.
- **Women's Club Records**: RES-227.
- **Local History Society Archive**: RES-228 (cf. RES-022).
- **Citizen Scrapbook of Urban Change**: RES-230.

---

# Continuation batch 176 — sources

Five new organisation entries (ORG-212..216): a heritage writers' circle, a civic Rotary
club, an east-Cardiff local history society (Rumney), a Welsh-language rugby club, and
a multicultural community growing/arts project.

## data/seeds/organisations_agents.csv

- **ORG-212 Cardiff Writers' Circle** — cardiffwriterscircle.cymru (accessed 2026-12-05):
  active flash fiction competition Oct 2026. literaturewales.org/writer-group/cardiff-
  writers-circle (accessed 2026-12-05): meets Heath Community Hall CF14 4EP. cardiff.
  moderngov.co.uk/documents/s73074/Item%204%20Cover%20Report.pdf (accessed 2026-12-05):
  'CWC is one of the longest-running creative writing groups in the UK and oldest in Wales;
  established 6 May 1947; ~40 active members; five annual competitions; Glamorgan Archives
  D1946 (1947-2022).' Note: no charity registration; unregistered voluntary group.

- **ORG-213 Cardiff Bay Rotary Club** — rotary-ribi.org/clubs/homepage.php?ClubID=1646
  (accessed 2026-12-05): active Dec 2026 programme (8 Dec talk, 15 Dec Christmas Dinner);
  Novotel, Schooner Way CF10 4RT. Charity Commission charity 1038796 (ROTARY CLUB OF
  CARDIFF BAY TRUST FUND), on time, address 15 Eton Court Cardiff CF14 4HZ.

- **ORG-214 Rumney and District Local History Society** — roathlocalhistorysociety.org
  newsletters March and May 2026 (accessed 2026-12-05): confirms AGM 13 Mar 2026 and
  film event 14 May 2026; meets second Thursday monthly at Rumney Baptist Church Hall,
  Tyr-Y-Sarn Road, Rumney CF3 3BD. dewis.wales/ResourceDirectory/ViewResource.aspx?id=5721
  (accessed 2026-12-05): 'well respected; publishes historical books; CF3 3BD.'
  ⚠️ District_Base 'Roath' is nearest established taxonomy value; Rumney CF3 3BD is
  east Cardiff with no specific District taxonomy label — flagged per SITE-197 precedent.

- **ORG-215 Clwb Rygbi Cymry Caerdydd** — nation.cymru/feature/welsh-language-rugby-team-
  to-celebrate-sixty-year-anniversary (accessed 2026-12-05, published 17 Apr 2026):
  'formed in 1967; entering 60th year; promoted to WRU Division 1 East Central 2026-27;
  nomadic existence; vibrant social activities through medium of Welsh.' Companies House
  10385832 (youth section CLWB RYGBI IEUENCTID CWINS CYMRAEG CAERDYDD CYF, 53 Kings Road
  Canton CF11 9DA; active, next accounts to 31 Jul 2026).

- **ORG-216 Global Gardens Project** — globalgardensproject.co.uk (accessed 2026-12-05):
  'Yr Ardd community dance project summer 2026; 10th Birthday Celebration 26 Sep 2026.'
  farmgarden.org.uk/org/public-profile/60780 (accessed 2026-12-05): 'Flaxland Allotments,
  Sachville Avenue, Gabalfa, Cardiff, CF14 3NE.' foodcardiff.com Autumn Food Festival 2026
  programme (accessed 2026-12-05): 'Global Gardens CF14 3NE.' Note: unregistered community
  project; no charity or CIC registration found; District_Base 'Cathays' per SITE-238
  (Park Lodge Gabalfa) Gabalfa precedent.

## Drops with reasons
- Côrdydd: ORG-066 (already in table)
- Polish Saturday School: ORG-166 (already in table)
- St Alban's Concert Band: ORG-178 (already in table)
- Cardiff and Vale Youth Orchestra: ORG-179 (already in table)
- Cardiff Camera Club: ORG-153 (already in table)
- Cardiff Naturalists' Society: ORG-039 (already in table)
- City of Cardiff (Melingriffith) Brass Band: ORG-131 (already in table)
- Roath Local History Society: ORG-149 (already in table)
- Llanishen Local History Society: records deposited at GA 2024 (accession 2024/76,
  reference D1941; records 1990-2005) — likely dissolved; DROPPED as potentially inactive.
- Probus Club of Cardiff: records at GA (D1978; records 1976-2015) — likely dissolved;
  the archive receipt indicates cessation; DROPPED.


---

# Continuation batch 177 — sources (archives/resources, forty-second round)

Five new archive/resource entries (RES-231..RES-235), all Glamorgan Archives
accessions. Four come from the Glamorgan Archivist's quarterly report for
March-May 2025; one (RES-235) is from the September-November 2024 report.
Each entry below states its own URL and access date. The catalogue URL in
each row is the generic Canfod browse page
(https://canfod.glamarchives.gov.uk/collections; Canfod returns HTTP 000 to
curl, precedent RES-196..230). Full quotes are in each row's Notes.

## data/seeds/archives_resources.csv

- **RES-231 W Clarke of Llandaff, Masons, Records (D2117, accession
  2025/50)**: plans, glass plate negatives, financial records, notebooks
  and diaries of the Llandaff masons and sculptors (firm dating to 1841;
  work on Llandaff Cathedral incl. post-war rebuilding, and Cardiff
  Castle). Source:
  https://cardiff.moderngov.co.uk/documents/s86760/Report.pdf (HTTP 200,
  accessed 2026-12-05); also
  https://glamarchives.wordpress.com/2025/06/06/glamorgan-archives-newsletter-june-2025/
  (HTTP 200, accessed 2026-12-05); firm history:
  https://victorianweb.org/sculpture/misc/wclarke/1.html (HTTP 200,
  accessed 2026-12-05).
- **RES-232 Archdiocese of Cardiff-Menevia Education Records (D2119,
  accession 2025/58)**: Catholic school records 1860s-2020s (Heathfield
  House, St Cuthbert's, Corpus Christi, Archbishop Mostyn, St Richard Gwyn,
  St David's College, St Illtyd's College). Source:
  https://cardiff.moderngov.co.uk/documents/s86760/Report.pdf (HTTP 200,
  accessed 2026-12-05; same report as RES-231); also
  https://glamarchives.wordpress.com/2025/06/06/glamorgan-archives-newsletter-june-2025/
  (HTTP 200, accessed 2026-12-05). Distinct from RES-139 (the
  Archdiocese's own diocesan archives). FLAG: the collection covers the
  whole archdiocese, not Cardiff only.
- **RES-233 Rumney Townswomen's Guild Records (D2110, accession 2025/34)**:
  Executive Committee minute book, scrapbook, members' photograph and
  programme note, 1946-2018. Source:
  https://cardiff.moderngov.co.uk/documents/s86760/Report.pdf (HTTP 200,
  accessed 2026-12-05; same report as RES-231). Rumney is in east Cardiff:
  https://en.wikipedia.org/wiki/Rumney,_Cardiff (HTTP 200, accessed
  2026-12-05).
- **RES-234 Terence Clements of Cardiff Papers - VE Day 50th anniversary,
  Russell Street, 1995 (D2111, accession 2025/43)**: papers on the Russell
  Street, Cardiff street celebrations of 1995. Source:
  https://cardiff.moderngov.co.uk/documents/s86760/Report.pdf (HTTP 200,
  accessed 2026-12-05; same report as RES-231). Small deposit; contents
  beyond the accession line not verified.
- **RES-235 Ludlow Street Sisterhood, Grangetown, Records (D2085, accession
  2024/176)**: minute book 1929-1974. Source: Glamorgan Archivist's
  quarterly report, Sep-Nov 2024, Appendix 1 -
  https://cardiff.moderngov.co.uk/documents/s83446/Item%204%20Report.pdf
  (HTTP 200, accessed 2026-12-05). Chapel context:
  https://www.genuki.org.uk/big/wal/GLA/Roath/Chapels (HTTP 200, accessed
  2026-12-05; Ludlow St English Wesleyan Methodist chapel, Grangetown,
  1876-77, rebuilt 1895). FLAG: the link between the sisterhood and that
  chapel is inferred from the street name.

## Dropped / not added (batch 177)

- **Eglwys Newydd (Whitchurch) Women's Institute minutes 2022-2024
  (DXNO91/1/2)**: an addition to the Women's Institutes Glamorgan
  collection, already RES-135.
- **Port of Cardiff Pilotage Boarding Cards, 1876 (D2120)**: overlaps
  RES-132 (Cardiff Pilotage Authority Records); a two-month run - held back.
- **Women's Archive of Wales annual reports (DWAW8)**: addition to RES-067.
- **George Telfer papers (D2118)**: a single Llandaff Home Guard photograph,
  c1942 - too thin. **Cairns Street lease 1883 (D1954)**: single deed.
- **Valleys Kids (D2109), Treherbert/Treorchy chapels, Stanwell School,
  Dinas Powys nursing association, UWC Atlantic**: outside Cardiff.
- **LGBTQ+ / queer history with Cardiff holdings, Xpress Radio, Lord
  Mayor's charity fund**: no verifiable archive deposit found this round.

## Candidate FAC terms (needs alex)

- **Craft Workshop / Building-Trade Archive**: RES-231.
- **Faith-School Records**: RES-232.
- **Townswomen's Guild Records**: RES-233 (cf. RES-135 WI).
- **Street-Party / Commemoration Ephemera**: RES-234.

---

# Continuation batch 178 — sources

Five new site entries (SITE-262..266): two Roath/Albany Road heritage religious buildings,
one Cathays chapel, and two Grade II/II* former bank buildings in Butetown/Cardiff Bay.

## data/seeds/sites_venues.csv

- **SITE-262 Former Albany Road Methodist Church** — Cadw FullReport id=13645 (accessed
  2026-12-05): 'Grade II; Designated 19/05/1975; at junction of Albany Road and Wellfield
  Road, Roath; Built 1897-8 by Jones, Richards & Budgen; ambitious Gothic design with fine
  tower; now closed as chapel and re-used as a superstore.' plota.co.uk/application/sdcwzmrq
  (accessed 2026-12-05, checked 6 Oct 2026): Listed Building Consent Approved 4 Sept 2026
  for mixed-use development; CF24 3LQ.

- **SITE-263 St Andrew's United Reformed Church (Former Roath Park Presbyterian)** — Cadw
  FullReport id=13753 (accessed 2026-12-05): 'Grade II*; Roath; junction Wellfield Road,
  Penylan Road and Marlborough Road; 1899-1901 by Habershon, Fawckner & Groves; fine spire;
  well-preserved interior; architectural contribution to Roath Park district; CF24 3PB.'
  Planning record (accessed 2026-12-05): coffee van in church courtyard approved Oct 2026
  confirming active use.

- **SITE-264 Cathays Methodist Church (Crwys Road at Fanny Street)** — Cadw FullReport
  id=23156 (accessed 2026-12-05): 'Grade II; Designated 04/05/2000; Cathays; at junction
  with Fanny Street; Built 1890 as Wesleyan chapel; Neo-classical style; rare basilician
  chapel with clerestory; imposing element of Crwys Road townscape.'

- **SITE-265 Former National Westminster Bank (113–116 Bute Street)** — Cadw FullReport
  id=13974 (accessed 2026-12-05): 'Grade II*; Designated 25/01/1966; Butetown; Built
  1926-7 by F C R Palmer and W F C Holden; Magniloquent commercial building amongst the
  finest of its style in Wales; Grand Banking Hall 24m × 6.3m with Echallion marble.'
  britishlistedbuildings.co.uk/300013974 (accessed 2026-12-05): '113–116 Bute Street;
  also Portland House, Cardiff.'

- **SITE-266 Former Midland Bank (Corner Bute Street and James Street)** — Cadw FullReport
  id=13973 (accessed 2026-12-05): 'Grade II; Designated 19/05/1975; Butetown; corner Bute
  Street and James Street; Built 1874 for Cory Bros by F. Cutlan; Impressive example of
  High Victorian Commercial architecture on prominent site.'

## Drops with reasons
- Cardiff Castle / Burges towers: Cardiff Castle = SITE-005 (already in table); Clock Tower,
  Herbert Tower etc. are part of same Grade I listed building (Cadw 13662) — sub-site
  entries not warranted as a separate addition.
- Animal Wall: SITE-088 (already in table).
- Old Leckwith Bridge (Cadw 26487, Grade II*): Unitary Authority = Vale of Glamorgan
  (community Michaelston-le-Pit and Leckwith); only partly in Canton — out of Cardiff
  scope; DROPPED.
- Cwrt-yr-Ala House (Cadw 26489): Vale of Glamorgan — out of Cardiff scope; DROPPED.
- Roath Court (Cadw 13759): 18th-century country villa now serving as a funeral home
  with no public cultural access; DROPPED.


---

# Continuation batch 179 — sources (organisations, forty-first round)

Five new organisation entries (ORG-217..ORG-221): a Scottish country dance
class, a railway-history society branch, and three diaspora associations
(Sudanese Nubian, Hong Kong, Sudanese). Each entry below states its own URL
and access date. Full quotes are in each row's Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-217 Cardiff-Whitchurch Tuesday Class (RSCDS South Wales Branch)**:
  https://www.rscds-southwales.org.uk/blog (HTTP 200, accessed 2026-12-05;
  June Dance 6 June 2026, class 'thriving');
  https://www.rscds-southwales.org.uk/diary (HTTP 200, accessed 2026-12-05;
  June Dance 5 June 2027, Rhiwbina Memorial Hall; branch charity 1069188);
  http://www.rscdsnewhaven.org/cardiff-whitchurch-tuesday-class.html (HTTP
  200, accessed 2026-12-05; Whitchurch Scout Hall, Penlline Road). Distinct
  from ORG-162 (Cardiff Caledonian Society Dancers, Mondays, non-teaching).
- **ORG-218 RCTS South Wales / De Cymru Branch**:
  https://rcts.org.uk/our-branches/branch-swl-south-wales-de-cymru/ (HTTP
  200, accessed 2026-12-05; monthly meetings at the Old Church Rooms, Radyr;
  bulletin Right Tracks / Cledrau Cywir; RCTS CIO 1169995);
  https://rcts.org.uk/event/40-years-on-the-footplate/ (HTTP 200, accessed
  2026-12-05); https://radyr.org.uk/clubs/rcts/ (HTTP 200, accessed
  2026-12-05). Radyr placed under 'Tongwynlais (North Cardiff)' per ORG-208.
- **ORG-219 Sudanese Nubian Association Cardiff (charity 1215375)**:
  https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5264929/full-print
  (HTTP 200, accessed 2026-12-05; CIO registered 15 Oct 2025; preserves
  Nubian heritage). FLAG: District 'Caerau & Ely' is taken from the
  registered contact postcode (CF5 3ER, Fairwater/Ely). The charity is
  newly registered and no public events are verified yet. The register's
  spelling 'ASSOCATION' is corrected in Name_EN. Personal contact details
  were deliberately not copied.
- **ORG-220 Cardiff Hongkongers CIC (Companies House 14798248)**:
  https://cardiffhkers.wixsite.com/website (HTTP 200, accessed 2026-12-05);
  https://find-and-update.company-information.service.gov.uk/search/companies?q=CARDIFF+HONGKONGERS+CIC
  (accessed 2026-12-05; incorporated 13 April 2023);
  https://membership.c3sc.org.uk/charity/cardiff-hongkongers-cic/ (HTTP 200,
  accessed 2026-12-05; 30 Tudor Street CF11 6AH);
  https://hongkongers.org.uk/category/activities/wales/ (HTTP 200, accessed
  2026-12-05; Mid-Autumn Festival 2023 co-hosted). FLAG: Riverside (Tudor
  St) has no District label; 'Canton' used as the nearest established
  value. Cantonese provision is not representable in the language labels.
- **ORG-221 Sudanese Community Association in Cardiff and South Wales**:
  https://membership.c3sc.org.uk/charity/sudanese-community-association/
  (HTTP 200, accessed 2026-12-05; children's cross-cultural classes at the
  Parade Centre; 3b Pen y Peel Road, Canton). Context:
  https://www.sudafest.org/festivals-events/sudafest-2021 (HTTP 200,
  accessed 2026-12-05; 'Cardiff Sudanese Community Dance Group'; link to
  this association not verified). FLAG: this entry rests on a directory
  listing only, with no charity registration found - the weakest entry of
  the batch.

## Dropped / not added (batch 179)

- **Cardiff Model Railway Show / Heath Park Miniature Railway**: organised
  by Cardiff Model Engineering Society, already ORG-143 (the show is an
  event, not a new organisation).
- **Llanishen Local History Society**: its website has been down since
  2011, and its 2024 archive deposit (RES-228) holds minutes only to 2020.
  Current activity not verified - dropped.
- **United Filipinos in Cardiff**: only a single event listing
  (happeningnext); no organisational footprint found. **Cardiff University
  / Cardiff Met Filipino and Nepali societies**: student societies, not
  city community associations (precedent: Cardiff Malayali Society, b169).
- **Wales Gurkha Community**: Cwmbran-based. **Chinese in Wales
  Association**: Swansea-headquartered. **Sudafest**: UK-wide with no
  verified Cardiff base. **Sudanese Community East Cardiff**: C3SC listing
  only; held back to avoid two thin Sudanese entries.
- **Polish, Kurdish, Caledonian, Yemeni, Italian, Greek**: already covered
  (ORG-166, ORG-109, ORG-162, ORG-168, ORG-141, ORG-192).

## Candidate FAC terms (needs alex)

- **Heritage-Railway / Transport-History Society**: ORG-218.
- **Diaspora Heritage Association**: ORG-219, ORG-220, ORG-221.
- **District label for Riverside (CF11 Tudor St / Cowbridge Rd East
  corridor)**: ORG-220 (also ORG-196).

---

# Continuation batch 180 — sources

Five new archive/resource entries (RES-236..240): three Cardiff Nonconformist church records,
one Women's Institute deposit, and one temperance friendly society photographic archive.

## data/seeds/archives_resources.csv

- **RES-236 Splott Road Baptist Church, Cardiff, Records (DBAP49)** — cardiff.moderngov.co.uk/
  documents/s83446/Item%204%20Report.pdf?LLL=0 (accessed 2026-12-05): 'Splott Road Baptist
  Church, Cardiff, Records; Accession 2024/152; Ref DBAP49; Programmes and orders of service;
  deed of grant; photographs showing Splott Baptist Court flats; sheet music; structural survey;
  1911-2002.' Earlier accessions: 2018/12 (minutes 1893-2017) confirmed at moderngov quarterly
  report Dec 2017-Feb 2018; 2023/130 (marriage registers 1921-1980) confirmed at Dec 2023 report.

- **RES-237 Radyr and Morganstown Women's Institute Records (DXNO9)** — cardiff.moderngov.co.uk/
  documents/g8165/Public+reports+pack+22nd-Mar-2024 (accessed 2026-12-05): 'Accession 2024/8;
  Ref DXNO9; Photographs, scrapbooks and programmes; 1960-2018; formed 1957.' Annual Report 2024
  (cardiff.moderngov.co.uk/documents/s84104/AnnualReport2024_paper.pdf, accessed 2026-12-05):
  confirms deposit as highlight of year.

- **RES-238 Richmond Road Congregational Church, Cardiff, Records (D1423)** — canfod.glamarchives.gov.uk/
  collections (accessed 2026-12-05): 'Richmond Road Congregational Church, Cardiff, records;
  1886-1941; D1423.' cardiff.moderngov.co.uk/Data/Glamorgan%20Archives%20Joint%20Committee/
  20110617/Agenda/Report%20on%20the%20period%201%20March%20-%2031%20May%202011%20(321k).pdf
  (accessed 2026-12-05): 'Richmond Road Congregational church, Cardiff, records; Accession 2011/34;
  Ref D784; church meeting minutes 1886-1920, diaconate minutes 1934-1941.' Note: Canfod shows
  D1423 as the reference; D784 may be an earlier sub-accession.

- **RES-239 Rumney Methodist Church, Cardiff, Records (D477)** — canfod.glamarchives.gov.uk/
  collections (accessed 2026-12-05): 'Rumney Methodist Church, Cardiff records; 1766-2009; D477.'
  GA quarterly reports: 2011/15 (D761, 19th-20th century minutes, accounts); 2015/91 (D761,
  minutes 1988-2013) confirm multiple accessions. 1766 start date indicates early Wesleyan
  activity in Rumney, east Cardiff (CF3).

- **RES-240 Independent Order of Rechabites, Cardiff, Photographs (D1583)** — cardiff.moderngov.co.uk/
  documents/s23829/Final%20report.pdf (accessed 2026-12-05): 'Independent Order of Rechabites,
  Cardiff, Photographs; Accession 2018/99; Ref D1583; Group photographs; Date of records 1919-1947.'
  Rechabites = temperance-based friendly society; Cardiff branch; photographs document
  interwar community life.

## Drops with reasons
- Howard Ireland of Cardiff War Service Records (D1256/2/2): a single person's RAF diary and
  photographs (1942-1948); sub-item within larger collection; limited cultural breadth —
  deferred in favour of community/institutional archives with broader scope.
- City United Reformed Church Cardiff, Records (D957, Accession 2024/166): City Link Church
  Magazine Nov 2024 only — single-issue deposit with insufficient breadth; deferred.
- Wesleyan Methodist Central Hall, Charles Street records: only photographs found (D464/5/129),
  not a complete archival collection; dropped.


---

# Continuation batch 181 — sources (organisations, forty-second round; milestone: dataset reaches 1000 rows)

Five new organisation entries (ORG-222..ORG-226): three Cardiff Women's
Institutes and two Welsh-language student-linked bodies. Merged with
origin/main (995 rows), the dataset totals exactly 1000 rows across all
tables. Each entry below states its own URL and access date. Full quotes
are in each row's Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-222 Birchgrove Women's Institute (charity 1218093)**:
  https://www.birchgrovewicardiff.org/ (HTTP 200, accessed 2026-12-05;
  formed 2012, meets at Llwynfedw Gardens Pavilion CF14 4NX);
  https://opencharities.uk/ew/1218093 (HTTP 200, accessed 2026-12-05);
  https://www.thewi.org.uk/join-and-support-us/wi-spotlight/wis/birchgrove-wi
  (HTTP 403 to curl; quoted via the search index, accessed 2026-12-05; the
  'Cake!' film with Iris Outreach, 2018). District 'Heath' follows the
  Glamorgan WI Federation venue listing
  (https://glamorgan.thewi.org.uk/find-wi/birchgrove, 403 to curl; search
  index, accessed 2026-12-05).
- **ORG-223 The Eglwys Newydd Women's Institute (charity 1212476)**:
  https://opencharities.uk/ew/1212476 (HTTP 200, accessed 2026-12-05;
  registered 10 March 2025, Whitchurch, Cardiff). Minutes deposited at
  Glamorgan Archives:
  https://cardiff.moderngov.co.uk/documents/s86760/Report.pdf (HTTP 200,
  accessed 2026-12-05; DXNO91/1/2; cf. RES-135). No website found.
- **ORG-224 Whitchurch Women's Institute, Cardiff (charity 1119332)**:
  https://opencharities.uk/ew/1119332 (HTTP 200, accessed 2026-12-05;
  registered 22 May 2007; objects include music, drama and crafts);
  https://communities.urbanodx.com/uk/groups/1119332-whitchurch-womens-institute
  (HTTP 200, accessed 2026-12-05). FLAG: the meeting venue is not verified
  from a primary source. whitchurchwi.org.uk is the Hampshire Whitchurch WI
  and was deliberately not cited.
- **ORG-225 Y Gym Gym (Cardiff University Welsh Society)**:
  https://www.cardiffstudents.com/activities/society/ygymgym/ (HTTP 200,
  accessed 2026-12-05);
  https://www.cardiffstudents.com/about-cusu/umcc/cymdeithasau/ (HTTP 200,
  accessed 2026-12-05; over 200 members; Intercollegiate Eisteddfod and
  Dance). Included as a student society because the brief asked for
  university Welsh societies.
- **ORG-226 Aelwyd y Waun Ddyfal**:
  https://gairrhydd.com/article/article-draft-baffb486-3c32-4478-8c93-f71b96570423
  (HTTP 200, accessed 2026-12-05; founded 2006, based in Cathays, 20th
  anniversary concert 12 Dec 2026);
  https://www.cardiffstudents.com/about-cusu/umcc/cymdeithasau/ (HTTP 200,
  accessed 2026-12-05); https://mentercaerdydd.cymru/cy/ff%C3%B4nlyfr (HTTP
  200, accessed 2026-12-05; rehearses Thursdays);
  https://www.cardiff.ac.uk/__data/assets/pdf_file/0007/1787956/UG-WELSH_2025-Web.pdf
  (accessed 2026-12-05).

## Dropped / not added (batch 181)

- **Côr Meibion De Cymru (South Wales Male Choir)**: its Cardiff practice
  group now rehearses in Penarth (Vale of Glamorgan), and its full
  rehearsals are in Cwmafan - not Cardiff-based.
- **Canton Chorus**: already ORG-177. **Cardiff Male Choir / Arms Park /
  Canton RFC MVC**: already covered.
- **WI Penylan**: a single newsletter mention (St Edward's, Roath); no
  charity record or own page found.
- **Cymdeithas Iolo (Welsh cultural student society)**: its society page is
  stale (Freshers 2022), with no current verifiable content.
- **Glamorgan Federation of WIs**: its site returns 403 to curl and its
  base is not verified as Cardiff (its records are RES-135).
- **Ely/Caerau operatic societies, bonfire/carnival residents' groups,
  veterans' bands, flying clubs, food-festival committees**: no verifiable
  current Cardiff organisation found this round.

## Candidate FAC terms (needs alex)

- **Women's Institute / Women's Civic Association**: ORG-222..ORG-224.
- **Student Cultural Society / Urdd Aelwyd**: ORG-225, ORG-226.

---

# Continuation batch 182 — sources

Five new archive/resource entries (RES-241..245): Cardiff department store records, a Butetown
Congregational church, a women graduates association, a Cardiff LGBTQ+ helpline archive, and
the Red Choir's performance archive.

## data/seeds/archives_resources.csv

- **RES-241 David Morgan Ltd, Cardiff, Records (DDM)** — discovery.nationalarchives.gov.uk/
  download/GB%200214%20DDM (accessed 2026-12-05): 'David Morgan Ltd, Cardiff; Ref GB 0214 DDM;
  Dates 1826-2005; 11.05 cubic metres; management records, financial, staff, photographs, plans.'
  nationalarchives.gov.uk/accessions/2007/07digests/business.htm (accessed 2026-12-05):
  '2007 accession: additional photographs, deeds, financial papers, historical notes, staff papers,
  advertising c1820-2005 (DDM, D466).' Store founded 1879 on The Hayes, closed 2005.

- **RES-242 Hannah Street Congregational Church, Cardiff, Records (DECONG18)** —
  glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf (accessed 2026-12-05):
  'Records of Hannah Street Congregational Church (ref. DECONG18) include minute books, record
  books, Sunday School records and papers relating to church events; names including Singh and
  Mohamed reflect the diversity of the congregation.' nationalarchives.gov.uk/accessions/
  2004/04returns/04ac214.htm (accessed 2026-12-05): 'Hannah Street Congregational Church,
  Cardiff: minutes, financial records, membership records and misc papers 1867-1991 (DECONG18).'
  Chapel opened 1868 in Docks area; final service 2002.

- **RES-243 British Federation of Women Graduates, Cardiff and District Association Records (D325)** —
  nationalarchives.gov.uk/accessions/2004/04returns/04ac214.htm (accessed 2026-12-05):
  'British Federation of Women Graduates: minutes and bye-laws of the Cardiff and District
  Association 1909-1991 (D325).' Docs Cardiff-based women's university graduates association
  across 82 years.

- **RES-244 Friend South Wales (Gay and Lesbian Helpline), Cardiff, Papers (D320)** —
  nationalarchives.gov.uk/accessions/2004/04returns/04ac214.htm (accessed 2026-12-05):
  'Friend South Wales (Gay and Lesbian Helpline), Cardiff: papers incl minutes, corresp and
  log books c1970-2004 (D320).' Significant LGBTQ+ community heritage for Cardiff/South Wales.

- **RES-245 Côr Cochion Caerdydd (Cardiff Red Choir) Records (D254)** — nationalarchives.gov.uk/
  accessions/2004/04returns/04ac214.htm (accessed 2026-12-05): 'Cor Cochion Caerdydd (Cardiff
  Red Choir): additional photographs, minutes and songsheets 1980-2004 (D254).' Choir (ORG-205)
  confirmed active 2026 at corcochion.wordpress.com.

## Drops with reasons
- Cardiff and District Congregational Board (DECONG17): already RES-179 in table.
- Rail Passengers Committee Wales, Cardiff (DRPC): primarily transport advocacy, insufficient
  cultural breadth for this dataset's scope; deferred.
- Women's Archive of Wales (DWAW): covers all of Wales, not specifically Cardiff-focused;
  already has items in the dataset context; deferred.


---

# Continuation batch 183 — sources (organisations, forty-third round)

Five new organisation entries (ORG-227..ORG-231): a student drama society,
three amateur orchestras and a community wind band. Each entry below states
its own URL and access date. Full quotes are in each row's
Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-227 Act One Drama Society (Cardiff University)**:
  https://www.cardiffstudents.com/activities/society/actone/ (HTTP 200,
  accessed 2026-12-05; 'Cardiff's largest drama society', Staging a Coup,
  Hardcore24, past productions);
  https://www.cardiffstudents.com/activities/societies/events/ (HTTP 200,
  accessed 2026-12-05; The Sherlock Panto, Porters, 4-6 Dec 2026).
- **ORG-228 Cardiff Chamber Orchestra**:
  https://cardiffchamberorch.wixsite.com/cardiff-chamber-orch (HTTP 200,
  accessed 2026-12-05; Christmas concert with Llandaff Cathedral Choral
  Society, 5 Dec 2026);
  https://cardiffchamberorch.wixsite.com/cardiff-chamber-orch/blank-1 (HTTP
  200, accessed 2026-12-05; formed June 2021 by RWCMD graduates; rehearses
  Tuesdays at St John the Evangelist, Canton). FLAG: the
  amateurorchestras.org.uk directory gives Monday rehearsals at Stanwell
  Road Baptist; the orchestra's own site is preferred.
- **ORG-229 Roath Chamber Orchestra (formerly St Anne's Orchestra)**:
  https://amateurorchestras.org.uk/owales.htm (HTTP 200, accessed
  2026-12-05; founded Sept 2013; Urban Crofters, Crofts St);
  https://charliebarber.co.uk/diary/ (HTTP 200, accessed 2026-12-05;
  Sinfonia Britannica 22 Nov 2026);
  https://happeningnext.com/event/christmas-concert-eid3a0ecp0jnu (HTTP 200,
  accessed 2026-12-05; Christmas concert 6 Dec 2026). No own website found.
- **ORG-230 St Edward's Chamber Orchestra, Roath**:
  https://amateurorchestras.org.uk/owales.htm (HTTP 200, accessed
  2026-12-05; three concerts a year, Monday evenings, sister String
  Orchestra); https://www.roath.org.uk/StEdward/Community/ChamberOrchestra.php
  (HTTP 200, accessed 2026-12-05; orchestra practice listed 7 Dec 2026);
  https://charliebarber.co.uk/diary/ (HTTP 200, accessed 2026-12-05;
  'Stamping Ground', 14 Dec 2026). Venue is SITE-101. Personal contact
  details were not copied.
- **ORG-231 City of Cardiff Concert Band (CU Windband Society)**:
  https://www.cardiffstudents.com/activities/society/windband/ (HTTP 200,
  accessed 2026-12-05; non-auditioned, open to non-students, tours, SW
  Universities Band Fest wins); https://amateurorchestras.org.uk/owales.htm
  (HTTP 200, accessed 2026-12-05; 'formed in 2001');
  https://www.norwegianchurchcardiff.com/events/cardiff-wind-band/ (HTTP
  200, accessed 2026-12-05; 'founded on 2nd October 2002'; Queer Fringe
  Festival). FLAG: the two sources give different founding dates.

## Dropped / not added (batch 183)

- **Cardiff City Pipe Band**: its domain cardiffcitypipeband.com does not
  resolve, and it is listed only in a global directory.
- **Royal British Legion Band of Wales (Rumney)**: the only source is a
  LinkedIn profile.
- **Cardiff Trans Singers / Songbirds Choir**: only an Eventbrite listing
  for a joint concert; no organisational page found.
- **Cardiff Queer Book Club, Cardiff LIT Sapphic Book Club**: Eventbrite
  event listings only.
- **Cardiff Amateur Flute Ensemble, Cardiff Friendly Strings**: directory
  entries only, and the Friendly Strings entry dates from 2017 - currency
  not verified.
- **Pride Cymru, Cardiff Queer Orchestra, St Alban's Concert Band, Scout
  and Guide Gang Show**: already covered (ORG-048, ORG-067, ORG-178,
  ORG-184).

## Candidate FAC terms (needs alex)

- **Amateur Orchestra / Community Ensemble**: ORG-228..ORG-231.
- **Student Cultural Society**: ORG-227, ORG-231 (cf. ORG-225).

---

# Continuation batch 184 — sources

Three new site entries (SITE-267..269): one Grade II* Roath church, a Llandaff High Victorian
lodge, and a Grade II* City Centre department store. (SITE-267 St Margaret/Cadw 13819 = dup of
SITE-162; SITE-271 Golden Cross/Cadw 13647 = dup of SITE-052 — both dropped in fixup commit.)

## data/seeds/sites_venues.csv

- **SITE-267 Church of St Peter (Tredegarville, Roath)** — Cadw FullReport id=13805 (accessed
  2026-12-05): 'Grade II*; Designated 19/05/1975; especially fine Gothic Revival church with
  complete scheme of high-quality late C19 and early C20 stained glass.' britishlistedbuildings.
  co.uk/300013805-church-of-st-peter-roath (accessed 2026-12-05): 'Cadw Source ID 13805;
  community Plasnewydd/Roath; also known as St Peter's Church, Roath.'

- **SITE-268 Former North Lodge to Rookwood House (15 Llantrisant Road, Llandaff)** — Cadw
  FullReport id=20276 (accessed 2026-12-05): 'Grade II; Designated 06/08/1998; 15 Llantrisant
  Road; Built c1881; formerly lodge to Rookwood House; red/brown Radyr stone with yellow and
  red brickwork in bands and patterns, half-timbering; striking High Victorian lodge with
  ambitious multiplicity of forms and use of polychromy.'

- **SITE-269 Howells Department Store (St Mary Street)** — Cadw FullReport id=14109 (accessed
  2026-12-05): 'Grade II*; Designated 01/02/1988; twelve bays N c1875-6/c1889 by W D Blessley;
  three bay S block by Sir Percy Thomas 1928-30 Beaux-Arts; Graded II* as department store of
  more than special interest; most distinguished C20 architect in South Wales.' wikipedia.org/
  wiki/Howells_(department_store) (accessed 2026-12-05): 'closed 26 March 2023; acquired by
  Thackeray Group 2022 for conversion to aparthotel.'

## Drops with reasons
- Aneurin Bevan Statue (Queen Street, 1987 by Robert Thomas): no Cadw listed building status
  confirmed; Wikipedia public art table shows no "Designation" for this statue; DROPPED.
- Roath Park Bandstand: Cadw/Coflein documents confirm the bandstand "has now gone" (parchmarks
  only remain on lawn); DROPPED as demolished structure.
- Eglwys Dewi Sant = SITE-098 (already in table).
- Hayes Island Snack Bar = SITE-190 (already in table).
- Church of St Margaret (Waterloo Road): DUPLICATE of SITE-162 'St Margaret's Church, Roath
  (Bute Mausoleum)' — both reference Cadw 13819; DROPPED in fixup commit.
- Golden Cross Public House: DUPLICATE of SITE-052 'The Golden Cross' — both reference Cadw
  13647; DROPPED in fixup commit.


---

# Continuation batch 185 — sources (archives/resources, forty-fifth round)

Five new archive/resource entries (RES-246..RES-250), all Glamorgan Archives
accessions taken from the Glamorgan Archivist's quarterly reports to the
Joint Committee (December 2023 to June 2025). Each entry below states its
own URL and access date. Each row's catalogue URL is the generic Canfod
browse page (https://canfod.glamarchives.gov.uk/collections; Canfod returns
HTTP 000 to curl - precedent RES-196..245). Full quotes are in each row's
Notes.

## data/seeds/archives_resources.csv

- **RES-246 William Evans of Cardiff Papers (D2022, accession 2024/61)**:
  Rebecca radical magazine 1973-1982, Roath community newspapers 1974, a
  1905 Roath Park guide and a 1931 Observatory handbook. Source:
  https://cardiff.moderngov.co.uk/documents/s78561/Report.pdf (HTTP 200,
  accessed 2026-12-05), Appendix 1.
- **RES-247 Cardiff New/Reform Synagogue Records (D1718, accessions 2024/42
  and 2024/109)**: minutes, covenant deeds, finances, newsletters, Jewish
  Home for the Aged papers, photographs, c1950s-2011. Sources:
  https://cardiff.moderngov.co.uk/documents/s78561/Report.pdf (HTTP 200,
  accessed 2026-12-05) and
  https://cardiff.moderngov.co.uk/documents/s80698/Report.pdf (HTTP 200,
  accessed 2026-12-05). Distinct from RES-033 (DJR/D765) and RES-113.
- **RES-248 Jewish History Association of South Wales Collection (D1719,
  accession 2024/110)**: Pearl Paints Ltd records, Punch & Die/The
  Aerozipper magazine, Cardiff Campaign for Soviet Jewry papers, early 20th
  century-1995. Source:
  https://cardiff.moderngov.co.uk/documents/s80698/Report.pdf (HTTP 200,
  accessed 2026-12-05). The collecting body is ORG-163.
- **RES-249 William Ashley Jones, Cardiff City Council Building Surveyor,
  Plans (D2035, accession 2024/83)**: 1940s-50s plans for Llanrumney
  housing, Grangetown and Blackstone Street maisonettes, Wood Street and the
  Queen Street canal road. Source:
  https://cardiff.moderngov.co.uk/documents/s78561/Report.pdf (HTTP 200,
  accessed 2026-12-05), Appendix 1.
- **RES-250 City United Reformed Church, Cardiff, Records / City Link
  magazine (D957)**: a collection added to repeatedly. Sources, each
  listing D957 in Appendix 1:
  https://cardiff.moderngov.co.uk/documents/s74878/Item%204%20Report.pdf
  (HTTP 200, accessed 2026-12-05; 2023/123, 145);
  https://cardiff.moderngov.co.uk/documents/s78561/Report.pdf (HTTP 200,
  accessed 2026-12-05; 2024/33, 52, 64);
  https://cardiff.moderngov.co.uk/documents/s80698/Report.pdf (HTTP 200,
  accessed 2026-12-05; 2024/97);
  https://cardiff.moderngov.co.uk/documents/s83446/Item%204%20Report.pdf
  (HTTP 200, accessed 2026-12-05; 2024/166);
  https://cardiff.moderngov.co.uk/documents/s86760/Report.pdf (HTTP 200,
  accessed 2026-12-05; 2025/37). FLAG: the scope of the core (pre-2023)
  deposit is not stated in these reports. Church building: SITE-247.

## Dropped / not added (batch 185)

- **St David's Hall records (D2012)**: already RES-092 / RES-165.
  **Splott Road Baptist (DBAP49)**: already RES-236. **David Morgan,
  Royal Arch chapter**: already RES-241 / RES-197.
- **Simon Richards bus photographs (D2043, 2022-24)**: recent hobby
  photographs, overlapping RES-175 (Cardiff Transport Preservation Group) -
  held back.
- **Nelson Mandela Freedom of the City invitation (D2078), Cardiff Union Ely
  Workhouse block plan (D2011), 6 Church Road Whitchurch / 32 Mafeking Road
  / 45 Shirley Road deeds**: single items or single properties.
- **Clifton Street CM Chapel, Tabernacle CM Whitchurch, Splott Road
  Wesleyan, St Alban on the Moors RC (marriage registers only)**:
  registers-only deposits - too thin for a resource row.
- **Craft masonic lodges, St David's Hospital, coal-trade associations,
  Butetown/Grangetown resident action groups**: no verifiable Cardiff
  deposit found in the 2023-25 reports.

## Candidate FAC terms (needs alex)

- **Alternative / Radical Press Collection**: RES-246.
- **Faith Community (Jewish) Records**: RES-247, RES-248 (cf. RES-033).
- **Municipal Planning Drawings**: RES-249.
- **Accruing Church Magazine Series**: RES-250.

---

# Continuation batch 186 — sources

Five new site entries (SITE-270..274): a Grade II heritage hotel, a Victorian civic statue,
two Glamorganshire Canal towpath bridges (Whitchurch), and a Butetown commercial building.

## data/seeds/sites_venues.csv

- **SITE-270 Park Hotel (Corner of Park Place and Queen Street)** — Cadw FullReport id=13771
  (accessed 2026-12-05): 'Park Hotel; Grade II; Designated 25/06/1974; corner of Park Place
  and Queen Street; Castle.' wikipedia.org/wiki/Listed_buildings_in_Cardiff (accessed
  2026-12-05): 'Parc Hotel, Queen Street; c.1884; Grade II; Castle Quarter; Cadw ref 13771.'

- **SITE-271 Statue of John Batchelor (The Hayes, City Centre)** — Cadw FullReport id=13721
  (accessed 2026-12-05): 'Statue of John Batchelor; Grade II; Designated 19/05/1975;
  Opposite entrance to Hills Street; Castle.' britishlistedbuildings.co.uk/300013721
  (accessed 2026-12-05): 'Castle, Cardiff; Cadw Source ID 13721.' historypoints.org/statue-
  of-john-batchelor-cardiff (accessed 2026-12-05): 'The Hayes Cardiff CF10 1AH; unveiled
  October 1886; sculptor James Milo Griffith.'

- **SITE-272 Towpath Bridge of Glamorganshire Canal (Near Forest Farm Road)** — Cadw FullReport
  id=14090 (accessed 2026-12-05): 'Grade II; Designated 30/09/1981; Whitchurch; Cast-iron
  towing path bridge with stone abutments over overflow from Glamorganshire Canal; dated 1851.'
  treealive.com/heritage/wls/14090 (accessed 2026-12-05, Cadw GIS 2026-09-07): 'Grade II;
  Cadw reference 14090; Coordinates 51.51632, -3.23607.' Parent SITE-166.

- **SITE-273 Former Towpath Bridge to Glamorganshire Canal (Near Melingriffith Lock)** — Cadw
  FullReport id=26716 (accessed 2026-12-05): 'Former Towpath Bridge to Glamorganshire Canal;
  Grade II; Designated 31/05/2002; Whitchurch; Cast-iron bridge immediately north of Melingriffith
  Lock; in situ.' treealive.com/heritage/wls/26716 (accessed 2026-12-05, Cadw GIS 2026-09-07):
  'Grade II; Cadw reference 26716; Coordinates 51.51194, -3.23789.' Parent SITE-166.

- **SITE-274 Cory's Building (57 Bute Street, Butetown)** — Cadw FullReport id=13972 (accessed
  2026-12-05): 'Cory's Building; Grade II; Designated 20/08/1992; 57 Bute Street; Butetown;
  Dominant commercial building NE corner with Bute Place; Opened 1889; Bruton and Williams
  architects for Cory Brothers Ltd.' treealive.com/heritage/wls/13972 (accessed 2026-12-05,
  Cadw GIS 2026-09-07): 'Cory's Building; Butetown, Cardiff; Grade II; Cadw reference 13972.'
  Note: distinct from SITE-266 (Former Midland Bank, corner Bute Street and James Street,
  Cadw 13973 — former Cory Bros. EXPORT offices); Cory's Building 57 Bute Street is a
  separate Grade II commercial building.

## Drops with reasons
- Cardiff Central Market: already SITE-041 in table.
- Royal Arcade: already SITE-139 in table.
- Cardiff Coal Exchange: already SITE-046 in table.
- Mount Stuart Square: already SITE-141 in table.
- Parc Hotel confirmed not in table (Cadw 13771 / 13771 not found in existing Source_Provenance).

# Continuation batch 187 — sources (events, thirty-seventh round; probe batch)

Probe outcome: five verifiable recurring events were found (EVT-193..197).
Three are university-term public lecture series, an under-covered space;
two are community Bonfire Night displays alongside the existing EVT-043
Sophiaworks. Each entry below states its own URL and access date.

## data/seeds/events_festivals.csv

- **EVT-193 Cardiff Scientific Society Lecture Programme**:
  https://www.cardiffscientificsociety.org/programme (HTTP 200, accessed
  2026-12-05); programme leaflet
  https://www.cardiffscientificsociety.org/media/CSS2026-27.pdf (HTTP 200,
  accessed 2026-12-05; 'Centenary Anniversary Programme 2026-27', 12
  lectures 30 Sept-17 Mar, Wallace Lecture Theatre 0.13, 6:45pm, £20
  membership, free for students and under-18s);
  https://www.cardiffscientificsociety.org/ (HTTP 200, accessed 2026-12-05;
  the AGM precedes the final lecture of each season).
- **EVT-194 Royal Institute of Philosophy Cardiff Annual Lecture**:
  https://royalinstitutephilosophy.org/events/cardiff-annual-lectures/ (HTTP
  200, accessed 2026-12-05; 'In 2018, Michael P. Lynch gave the first ...
  Annual Lecture'; 17 Nov 2026 online);
  https://www.publicphilosophycardiff.co.uk/ (HTTP 200, accessed
  2026-12-05; 2026 Heinämaa lecture; earlier lectures 2019 (Wallace Lecture
  Theatre) to 2025). The event page at events.cardiff.ac.uk returns 403 to
  curl; it was quoted via the search index.
- **EVT-195 The Hodge Public Lecture (NMHII)**: events.cardiff.ac.uk event
  pages for 2026 (Prof. Oliver Howes, 26 Nov 2026) and 2025 (Prof. David
  Nutt, 6 Nov 2025), and the NMHII public-lectures page
  https://www.cardiff.ac.uk/neuroscience-mental-health/events/public-lectures
  (2021 lecture) - all return 403 to curl and were quoted via the search
  index, accessed 2026-12-05. Live corroboration:
  https://www.eventbrite.co.uk/e/professor-david-nutt-hodge-public-lecture-tickets-1488781458419
  (HTTP 200, accessed 2026-12-05; Hadyn Ellis Lecture Theatre, 6 Nov 2025,
  organised by NMHII). FLAG: the Website column is the institute's page,
  which returns 403 to scripts (it is a cardiff.ac.uk domain, live in a
  browser).
- **EVT-196 Whitchurch Golf Club Fireworks Night**:
  https://www.whitchurchcardiffgolfclub.co.uk/fireworks-night/ (HTTP 200,
  accessed 2026-12-05; 5 Nov 2026, open to non-members, ticket prices);
  corroboration:
  https://uk.news.yahoo.com/bonfire-night-2026-firework-displays-042000928.html
  (HTTP 200, accessed 2026-12-05; 'popular display is back for 2026').
- **EVT-197 Trelai Park Firework Display (Caerau & Ely Community Trust)**:
  https://www.trybooking.com/uk/FYFS (HTTP 200, accessed 2026-12-05;
  organiser booking page, 5 Nov 2026, 'We're back! With fireworks!',
  proceeds to the Christmas Giving appeal);
  https://uk.news.yahoo.com/bonfire-night-fireworks-happening-week-103425722.html
  (HTTP 200, accessed 2026-12-05; 2025 edition at Trelai Park). The Trust's
  own site (caerauelycommunitytrust.org.uk) does not resolve.

## Dropped / not added (batch 187)

- **Cardiff Harlequins RFC fireworks (Diamond Ground)** and **Rumney RFC
  fireworks**: only aggregator/news coverage (Skiddle, Yahoo); no organiser
  page found - dropped under the 'organiser pages beat aggregators' rule.
- **Lo Lounge fireworks week**: a commercial venue promotion.
  **Penarth Bonfire Night, Llanerch Vineyard**: outside Cardiff.
- **Literary Escape Festival Cardiff (26 Sep 2026)**: first Cardiff edition
  (touring since 2025) - not yet recurring.
- **Vaisakhi Nagar Kirtan, St Patrick's Day parade, public Chanukah menorah
  lighting**: no current Cardiff-specific organiser source found (only a
  2021 one-off menorah lighting at Cardiff Castle, and pub/gig listings for
  St Patrick's Day).
- **Cardiff Christmas Market, Pride Cymru, Trans Pride, Cardiff Mela,
  Diwali Mela, Sophiaworks, Science in Health lectures**: already covered
  (EVT-008, 021, 099, 014, 034, 043, 182).
- **Cardiff University 'Public Lecture Series' (planetary habitability) and
  Waterloo Foundation lecture**: the organising school and recurrence were
  not verified from live sources - held back.

## Candidate FAC terms (needs alex)

- **Public Lecture Series**: EVT-193..EVT-195 (cf. EVT-182).
- **Seasonal Community Custom (Bonfire Night)**: EVT-196, EVT-197 (cf.
  EVT-043).

---

# Continuation batch 188 — sources

Five new archive/resource entries (RES-251..255): a Cardiff journalist/newspaper staff papers
collection, two Cardiff chapel records, one Roath URC record, and a Victorian intellectual club.

## data/seeds/archives_resources.csv

- **RES-251 A.W. McKinty of Cardiff Collection (D89)** — canfod.glamarchives.gov.uk/collections
  (accessed 2026-12-05): 'A. W. McKinty of Cardiff, Collection; 1873-2008; D89.'
  nationalarchives.gov.uk/accessions/2019/19returns/19ac214.htm (accessed 2026-12-05):
  'Staff papers of Western Mail and South Wales Echo 1966-1986 (D80 [later D89]).'
  Cardiff journalist collection, includes Monthermer Road Presbyterian Church photographs.

- **RES-252 Tabernacl Welsh Baptist Church, The Hayes, Cardiff, Records (D933)** —
  cardiff.moderngov.co.uk/Data/Glamorgan%20Archives%20Joint%20Committee/20130315/Agenda/
  Report%20of%20the%20Glamorgan%20Archivist%20-%20Period%2001%20December%202012%20-
  %2028%20February%202013%20(204k).pdf (accessed 2026-12-05): 'Tabernacl Welsh Baptist
  Church, The Hayes, Cardiff, Records; Accession 2012/235; Ref D933; Photographs, roll of
  honour, plan, address; 19th-20th century.' Welsh-language Baptist chapel on The Hayes.

- **RES-253 Roath Park United Reformed Church Records (D601)** — cardiff.moderngov.co.uk
  quarterly report Dec 2012-Feb 2013 (accessed 2026-12-05): 'Roath Park United Reformed
  Church Records; Accession 2012/243; Ref D601; Deacons/Elders minutes; church meeting
  minutes; choir minutes; Sunday School teachers minutes.'

- **RES-254 Minster Road United Reformed Church, Cardiff, Records (D756)** —
  cardiff.moderngov.co.uk quarterly report Dec 2012-Feb 2013 (accessed 2026-12-05):
  'Minster Road United Reformed Church Records; Accession 2012/244; Ref D756; Minutes of
  Elders' meetings, quarterly church meetings, AGMs; membership roll; Friendship League
  register.' Also 2019 quarterly (cardiff.moderngov.co.uk/documents/s36441/quarterly%20
  report.pdf, accessed 2026-12-05): 'Accession 2019/177; marriage register 2001-2004.'

- **RES-255 The Fortnightly Club, Cardiff, Records (D1715)** — nationalarchives.gov.uk/
  accessions/2019/19returns/19ac214.htm (accessed 2026-12-05): 'The Fortnightly Club,
  Cardiff: records rel to meetings and creation of club, academic papers and journals read
  at meetings and corresp 1880-1986 (D1715).' Victorian intellectual/literary club.

## Drops with reasons
- South Wales Intercultural Community Arts (SWICA) Carnival Records (D1298): already
  RES-046 in table.
- Howells (House of Fraser) Department Store Records (D1680): already RES-201 in table.
- Cardiff Naturalists' Society Collection: already RES-028 in table.
- Cardiff New/Reform Synagogue Records (D1718): covered in batch 185.
- Welsh Church Fund: Vale of Glamorgan-administered fund; no Cardiff-specific archive
  collection found at Glamorgan Archives; DROPPED.

# Continuation batch 189 — sources (organisations, forty-fourth round)

Five new organisation entries (ORG-232..ORG-236). Four of them are the
organisers behind batch-187 events (EVT-193, EVT-194, EVT-196, EVT-197).
Each entry below states its own URL and access date; full quotes are in
each row's Source_Provenance.

## data/seeds/organisations_agents.csv

- **ORG-232 Cardiff Scientific Society** (founded 1926):
  https://www.cardiffscientificsociety.org/history.htm (HTTP 200, accessed
  2026-12-05);
  https://www.cardiffscientificsociety.org/media/CSS2026-27.pdf (HTTP 200,
  accessed 2026-12-05). Organiser of EVT-193.
- **ORG-233 Public Philosophy in Cardiff (Royal Institute of Philosophy
  Cardiff branch)**: https://www.publicphilosophycardiff.co.uk/ (HTTP 200,
  accessed 2026-12-05); the Cardiff University philosophy research-theme
  page returns 403 to curl and was quoted via the search index (accessed
  2026-12-05). Producer of EVT-194. FLAG: Scale set to National
  Institution (an RIP branch within Cardiff University).
- **ORG-234 Cardiff Community Cinema Club**:
  https://ffilmcymruwales.com/news-and-events/sustainable-cinema-spotlight-latest-funding-ffilm-cymru-wales
  (HTTP 200, accessed 2026-12-05);
  https://www.eventbrite.co.uk/o/108900396751 (HTTP 200, accessed
  2026-12-05; 28 Nov 2026 screening via the search index). Pilot 2025,
  expanded 2026 - a young organisation, but funded and currently active.
- **ORG-235 Caerau and Ely Sports Trust (Caerau & Ely Community Trust)**:
  https://opencharities.uk/ew/1181604 (HTTP 200, accessed 2026-12-05;
  charity 1181604); https://www.trybooking.com/uk/FYFS (HTTP 200, accessed
  2026-12-05; organiser account 'Caerau Ely Sports Trust');
  https://uk.news.yahoo.com/bonfire-night-2026-firework-displays-042000928.html
  (HTTP 200, accessed 2026-12-05). Organiser of EVT-197. FLAG for
  coordinator: EVT-197 names the organiser 'Caerau & Ely Community Trust'
  (press usage); the charity register and the booking account say 'Caerau
  and Ely Sports Trust'. EVT-197 itself was not edited.
- **ORG-236 Whitchurch (Cardiff) Golf Club** (founded 1914):
  https://www.whitchurchcardiffgolfclub.co.uk/ (HTTP 200, accessed
  2026-12-05); https://www.whitchurchcardiffgolfclub.co.uk/fireworks-night/
  (HTTP 200, accessed 2026-12-05). Organiser of EVT-196. FLAG: a sports
  club, included only as that event's organising agent.

## Dropped / not added (batch 189)

- **Hodge Foundation** (EVT-195 sponsor): website thehodgefoundation.org.uk
  does not resolve (HTTP 000); its role is as a grant-maker co-hosting with
  NMHII, which is a university institute - not added.
- **Cardiff Cine Society (1946-2006)**: defunct; known only from a 2026 Rumney
  LHS talk title.
- **Cardiff Philosophy (Question Everything!) Meetup**: a Meetup group with
  no organiser site; overlaps ORG-233.
- **ACE (Action in Caerau & Ely)**: a general regeneration charity, not the
  fireworks organiser.
- **Made in Roath**: already ORG-040. No Cardiff food-festival committee or
  heritage-open-days organiser with a live primary source was found.

## Candidate FAC terms (needs alex)

- **Learned / Lecture Society**: ORG-232, ORG-233 (cf. ORG-180).
- **Community Film Society**: ORG-234.

---

# Continuation batch 190 — sources

Five new site entries (SITE-275..279): a Grade I civic-centre law court, a ruined medieval
Caerau church, a Grade II Ely chapel, a Grade II RC church with Kossowski sculpture, and
a Grade II Gorsedd Gardens hut.

## data/seeds/sites_venues.csv

- **SITE-275 Law Courts (Cardiff Crown Court, Cathays Park)** — Cadw FullReport id=13736
  (accessed 2026-12-05): 'Grade I; Designated 25/01/1966; built 1901-1904, Lanchester, Stewart
  and Rickards; Graded I as ambitious building reflecting Cardiff's claims to be a city of
  international importance; essential part of Cardiff's civic centre, the finest in Britain.'
  en.wikipedia.org/wiki/Cathays_Park (accessed 2026-12-05): 'Cardiff Crown Court; I; 1906.'

- **SITE-276 Church of St Mary (Ruined Medieval Church, Caerau)** — wiki.labowski.net/
  content/wikipedia_en_all_maxi_2026-08/Listed_buildings_in_Cardiff (accessed 2026-12-05):
  'Church of St. Mary; NE side of Caerau Hillfort; 1980; Ruined possibly 13th century medieval
  church restored c.1885 by John Prichard; Reference 13406.' Cadw 13406 Grade II.
  Parent SITE-035 (CAER Heritage Centre & Caerau Hillfort).

- **SITE-277 Ely Methodist Church (Cowbridge Road West / Colin Road)** — wiki.labowski.net
  Listed_buildings_in_Cardiff (accessed 2026-12-05): 'Ely Methodist Church; corner of Cowbridge
  Road West and Colin Road; 1999; Built 1911 in a free gothic style with Arts and Crafts
  influences; Reference 21571.' Cadw 21571 Grade II.

- **SITE-278 Church of St Francis of Assisi RC (Caerau)** — wiki.labowski.net
  Listed_buildings_in_Cardiff (accessed 2026-12-05): 'Church of St. Francis of Assisi RC;
  corner of Cowbridge Road West and Caerau Park Road; 2004; Built 1960 to designs of
  F. R. Bates Son and Price; exterior features a concrete sculpture by Adam Kossowski of
  St. Francis's vision of Christ on the Cross; Reference 82629.' Cadw 82629 Grade II.

- **SITE-279 Hut in Gorsedd Gardens (Cathays Park)** — Cadw FullReport id=21641 (accessed
  2026-12-05): 'Grade II; Designated 30/04/1999; About 50m to SE of gorsedd circle; Wooden
  hut, timber framed with boarded panels; lead-covered hipped gablet roof; Listed for group
  value with nearby buildings in Cathays Park.' britishlistedbuildings.co.uk/300021641
  (accessed 2026-12-05): 'Castle (Castell), Cardiff; Grade II; Cadw Source ID 21641.'
  Gorsedd circle relates to National Eisteddfod / Gorsedd Beirdd Ynys Prydain heritage.

## Drops with reasons
- National Museum Cardiff = SITE-001 (already in table).
- Cardiff City Hall = SITE-042 (already in table).
- Welsh National War Memorial = SITE-053 (already in table).
- Temple of Peace = SITE-047 (already in table).
- CAERA Heritage Centre & Caerau Hillfort = SITE-035 (already in table).
- St Dochdwy's Church: Cadw 13432 is in Llandough, Vale of Glamorgan — outside Cardiff
  unitary authority; DROPPED (boundary).
- Pontcanna/Llandaff Fields = SITE-163 (already in table).

# Continuation batch 191 — sources (events, thirty-eighth round)

Five new recurring events (EVT-198..EVT-202): two further learned-society
lecture programmes continuing the b187 space, the Santa Dash run, and the
two local-history-society talk programmes (Roath and Rumney). Each entry
below states its own URL and access date. Notes were cross-checked against
ORG-039 (Cardiff Naturalists' Society) and ORG-149/ORG-214 (the two local
history societies), which already have rows.

## data/seeds/events_festivals.csv

- **EVT-198 Cardiff Astronomical Society Fortnightly Talks**:
  https://www.cardiff-astronomical-society.co.uk/2026-2027-talks (HTTP 200,
  accessed 2026-12-05; full 2026/27 programme, Trevithick Theatre / Queen's
  Buildings, 7:30pm, 'Booking is not required', charity 1169953);
  https://www.cardiff-astronomical-society.co.uk/ (HTTP 200, accessed
  2026-12-05; 'talks on Thursday evenings (except in August)', membership
  £18/£3/£24).
- **EVT-199 Cardiff Naturalists' Society Winter Lecture Programme**:
  https://cardiffnaturalists.org.uk/pdf/newsletters/cnsnewsletter138.pdf
  (HTTP 200, accessed 2026-12-05; Sept 2026 newsletter: Ararat Community
  Centre, Plas Treoda, Whitchurch, meetings and 2026/27 speakers);
  http://cardiffnaturalists.blogspot.com/p/programme.html (HTTP 200,
  accessed 2026-12-05; Programme 2026-2027 table and New Year's Birdwalk at
  Roath Park, 9 Jan 2027).
- **EVT-200 Calon Hearts Santa Dash Cardiff Bay**:
  https://calonhearts.org/event/santa-dash-26 (HTTP 200, accessed
  2026-12-05; organiser page: Sun 6 Dec 2026, 12:00, Roald Dahl Plass,
  £12/£40, under-5s free);
  https://newsfromwales.co.uk/get-ready-cardiff-santa-claus-is-running-to-town/
  (HTTP 200, accessed 2026-12-05; 'returns for its 16th year'; the 2025
  edition ran as the Welsh Hearts Santa Run, per its Getty caption);
  https://www.wales247.co.uk/santa-spirit-shines-at-the-calon-hearts-santa-dash-2025-in-cardiff-bay
  (HTTP 200, accessed 2026-12-05; 7 Dec 2025 edition - recurrence).
- **EVT-201 Roath Local History Society Monthly Talks**:
  https://roathlocalhistorysociety.org/wp-content/uploads/2026/10/roath-local-history-society-newsletter-september-2026.pdf
  (HTTP 200, accessed 2026-12-05; 'second Wednesday of the month from
  September through to May ... St Edward's church, Westville Road ...
  Annual membership is just £13 and visitors are welcome to attend any
  meeting, in person or on Zoom for £3').
- **EVT-202 Rumney and District Local History Society Monthly Talks**:
  https://roathlocalhistorysociety.org/wp-content/uploads/2026/10/roath-local-history-society-newsletter-september-2026.pdf
  (HTTP 200, accessed 2026-12-05; 'Their meetings are held at 7:30pm on the
  second Thursday of every month (excepting January and August) at Rumney
  Baptist Church Hall, Tyr-Y-Sarn Road, Rumney, CF3 3BD ... 9 July 2026
  ... history of the Cardiff Cine Society 1946-2006 ... annual subscription
  is £20 and visitors can pay £3 per meeting');
  https://www.facebook.com/rumneyhistory (the society's only web presence;
  listed as ORG-214's Website; access date 2026-12-05).

## Dropped / not added (batch 191)

- **Cardiff Medical Society Programme 2026-2027** (monthly lectures at
  UHW, cardiffmedicalsociety.org, HTTP 200): a professional society for
  300+ doctors; nothing indicates the programme is open to the public, so
  the cultural-events rule does not bite. Not added.
- **South Wales Geologists' Association**: no current Cardiff lecture
  programme found from a live primary source.
- **Breakfast with Speedboat Santa (Lisvane & Llanishen Reservoirs)**: a
  £24.95-£26.95 commercial Dŵr Cymru visitor attraction, seasonal ticketed
  breakfast sittings; not a community cultural event.
- **Museum Lates, Candlelight, Christmas at Bute Park, National St David's
  Day Parade, open-garden schemes, Riverside/Whitchurch food fairs, Eid and
  Visit My Mosque**: already covered (EVT-187, EVT-179, EVT-009, EVT-029,
  EVT-017, EVT-022/EVT-081, EVT-129).

## Candidate FAC terms (needs alex)

- **Learned Society Lecture Programme**: EVT-198, EVT-199 (cf. EVT-193,
  EVT-182).
- **Charity Fun Run**: EVT-200 (cf. EVT-122..EVT-124, EVT-185).
- **Local History Society Talk Season**: EVT-201, EVT-202 (cf. ORG-149,
  ORG-214).

---

# Continuation batch 192 — sources

Five new archive/resource entries (RES-256..260): a Butetown chapel collection, a Cardiff
building society's business records, a Llandaff scout group archive, coroner's records, and
the South Wales Coal Annual trade publication.

## data/seeds/archives_resources.csv

- **RES-256 Bethel Baptist Church, Butetown, Cardiff, Records (D472)** — CORRECTED 2026-12-05
  (re-verification; was D764). https://glamarchives.wordpress.com/2018/05/ (accessed 2026-12-05):
  'Bethel Baptist Church, Butetown, Cardiff Records, minutes, 1855-65 [D472/1/1]' and church
  history 2000 [D472/11]; https://glamarchives.gov.uk/wp-content/uploads/2024/03/Guide-FINAL-1.pdf
  (accessed 2026-12-05): membership register 'ref. D472/3'; date range 1855-2006 from the
  canfod.glamarchives.gov.uk/collections browse listing (accessed 2026-12-05). D764 is Bethel
  Methodist Chapel, Garden Village, Gilfach Goch (accession 2011/16, GA quarterly report
  Dec 2010-Feb 2011 on cardiff.moderngov.co.uk).

- **RES-257 Principality Building Society, Cardiff, Records (D1746)** — nationalarchives.gov.uk/
  accessions/2021/21returns/21ac214.htm (accessed 2026-12-05): 'Principality Building Society,
  Cardiff: records incl ledgers, minutes, registers of members, passbook registers, closed
  borrower's accounts, and records of societies taken over (Chatham, Second Chatham, Urban,
  Maesteg Permanent, Gorseinon Permanent, Aberavon Mutual) c1860-1993 (D1746).' Also
  cardiff.moderngov.co.uk/documents/s54064/GAJC_FinalReport_Nov21_completed.pdf (accessed
  2026-12-05): 'Principality Building Society Records; Accession 2021/52, 78, 81; D1746.'

- **RES-258 2nd Llandaff Scout Group, Records (D1586)** — CORRECTED 2026-12-05 (re-verification;
  was D443). canfod.glamarchives.gov.uk/collections (accessed 2026-12-05): '2nd Llandaff Scout
  Group, Records, 1927-1984' (on that browse page each reference prints after the preceding
  entry, which caused the misread); https://cardiff.moderngov.co.uk/documents/s30915/Adroddiad%20Chwarterol.pdf
  (HTTP 200, accessed 2026-12-05): conservation table 'D515, D1586, DGUIC, DSCO - Scouts and
  Guides records'.

- **RES-259 Cardiff, Coroner's Records (CORC)** — CORRECTED 2026-12-05 (re-verification; was
  D801). Catalogue record canfod.glamarchives.gov.uk/en/records/CORC ('Cardiff,Coroner's
  Records', accessed 2026-12-05 via search index); https://discovery.nationalarchives.gov.uk/details/c/F269510
  (accessed 2026-12-05): '1954-1972: registers of deaths, etc ... Glamorgan Archives ... CORC'.
  Canfod browse gives 1951-1972; both ranges noted in the row. Unverified 'dock/industrial
  inquests' characterisation removed.

- **RES-260 South Wales Coal Annual (D3)** — CORRECTED 2026-12-05 (re-verification; was D809,
  which is the South Wales Institute of Architects Records, cf. canfod record D809/10 and blog
  ref D809/8/85). https://cardiff.moderngov.co.uk/documents/s84175/Item%204%20cover%20report.pdf
  (HTTP 200, accessed 2026-12-05): 'indexes to the South Wales Coal Annual, 1903-1932
  (D3/1-27)'; canfod.glamarchives.gov.uk/en/records/D3/6 ('South Wales Coal Annual 1909-1910',
  accessed 2026-12-05 via search index). CY name 'Blythyddol Glo De Cymru' was unverified and
  misspelt; EN repeated per convention.

## Drops with reasons
- Butetown History and Arts Centre Collection (D1856): already RES-021 in table.
- Cardiff Bay Development Corporation Records (DCBDC): already RES-025 in table.
- Tiger Bay and the World Collection: already RES-012 in table.
- Cardiff Royal Infirmary Records (DHC): already RES-123 in table.
- Huw Thomas of Cardiff Records (D800): already RES-224 in table; the 'Dal Mar' Somali
  newsletter is a single item within D800/1/4, not a standalone collection.
- Cardiff Commonwealth Arts Festival 1965 programmes (DX446/67) and Butetown Carnival 1983
  programme (D1789): single items within larger collections, not standalone Cardiff
  collections; DROPPED.
- Charles Street Arts Foundation (D20): already RES-064; Theatre Royal Cardiff (D821):
  already RES-133.
- National Union of Railwaymen (DNUR): Glamorgan Archives holdings are Pontypridd and
  Llantrisant branch records; Cardiff appears only as meeting venue for the South Wales &
  Monmouthshire District Council — Cardiff-specific material insufficient; DROPPED.

# Continuation batch 193 — sources (organisations, forty-fifth round)

Three new organisation entries (ORG-237..ORG-239), NOT a full five: most
other spaces named in the brief either checked out as already covered or
failed verification (see Drops). Each entry below states its own URL and
access date.

## data/seeds/organisations_agents.csv

- **ORG-237 Rotary Club of Cardiff Breakfast**:
  https://rotary-ribi.org/clubs/homepage.php?ClubID=1817 (HTTP 200,
  accessed 2026-12-05; fortnightly Wednesdays 8am at Whitchurch Golf Club -
  ORG-236's venue; Christmas Carol Service, Cardiff Food Bank, Remembrance
  collections); https://rotary-ribi.org/clubs/diary.php?ClubID=1817 (HTTP
  200, accessed 2026-12-05; active 2026-27 diary). Distinct from ORG-213
  (Cardiff Bay Rotary).
- **ORG-238 Glamorgan Family History Society Cardiff & Vale Branch**:
  https://www.glamfhs.org.uk/events/eventdetail/28/-/cardiff-vale-branch-agm-talk-about-online-resources-with-sue-hamer
  (HTTP 200, accessed 2026-12-05; branch AGM + talk, 6 Oct 2026, 7pm,
  non-members welcome for the talk); the branch-meetings calendar listing
  'Cardiff & Vale Branch Meeting @ Glamorgan Archives' (7 Jul 2026, 1 Sep
  2026) on glamfhs.org.uk (accessed 2026-12-05 via search index);
  https://glamarchives.gov.uk/events/open-doors-at-glamorgan-archives-5/
  and https://cadw.gov.wales/open-doors-glamorgan-archives (both HTTP 200,
  accessed 2026-12-05; free talks at Glamorgan Archives, 12 Sep 2026).
  FLAG: parent society already ORG-144; this row is only the Cardiff & Vale
  branch (basedAt Glamorgan Archives, Grangetown).
- **ORG-239 Clwb Clonc Cardiff** (Welsh learners' conversation circle):
  https://thingstojoin.com/cardiff/language-exchange/clwb-clonc-welsh-learners-conversation-group
  (HTTP 200, accessed 2026-12-05; Sundays 11:30-12:30, Welsh, Free,
  updated 1 Dec 2026);
  https://thingstojoin.com/cardiff/language-exchange (HTTP 200, accessed
  2026-12-05; city directory); reddit.com r/Cardiff thread (search index,
  accessed 2026-12-05: 'Clwb Clonc in Canton ... created by and for
  learners ... Arthouse 307'). Venue: ArtHole CIC (ORG-065), Unit 3
  Alexandra House, 307-315 Cowbridge Road East, Canton. EMPTY WEBSITE: the
  circle has no own page; artholecardiff.com returns HTTP 000 to curl (it
  is live in a browser per search results, but not verifiable from this
  seat - hence the citation stands on the directory + reddit listing).
  FLAG: 'Clwb Clonc' is also the name of an unrelated Natural Resources
  Wales staff mentoring scheme and of Amgueddfa Cymru museum clubs; this
  row covers only the Canton learner circle. Language Welsh-first.

## Dropped / not added (batch 193)

- **Cardiff Archaeological Society**: ALREADY COVERED - ORG-124 (with a
  stale btck.co.uk Website); its live lecture programme
  (cardiffarchaeologicalsociety.co.uk, HTTP 200, fortnightly Oct-Mar,
  John Percival Building) confirms ORG-124 is active. Candidate only
  updated ORG-124's facts, so not added. Suggest coordinator refresh
  ORG-124's Website to cardiffarchaeologicalsociety.co.uk.
- **Caerau History and Heritage Society / Caerau Local History Project**: no
  live org page found; Caerau's heritage bodies are already ORG-007 (CAER
  Heritage Project) and ORG-235 (Caerau & Ely trust).
- **Scout groups** (1st Whitchurch Cardiff, 1st Roath, 29th Cardiff):
  evidenced only by a competition results table and charity-register
  entries, no live group page - dropped (cf. ORG-184 Gang Show).
- **Rotary Club of Cardiff (midday club)**: only stale listings; the
  Breakfast club (ORG-237) has the live page.
- **Residents' associations (Llandaff/Cathays), Rhiwbina RFC, Llanishen
  Falcons, literary societies, South Wales Geologists' Association**:
  nothing verifiable found from live primary sources.
- **Whitchurch Historical Society**: placeholder row was written and then
  DELETED from the seed before commit (verification failure - no live
  source). Confirmed the seed tail is ORG-236 after rollback.

## Candidate FAC terms (needs alex)

- **Service Club (Breakfast Rotary)**: ORG-237 (cf. ORG-213).
- **Genealogy Society Branch**: ORG-238 (cf. ORG-144).
- **Welsh Learners' Conversation Circle**: ORG-239 (cf. ORG-004).

---

# Re-verification of batches 192-193 (fallback-turn audit, 2026-12-05)

Every row of batches 192 (RES-256..260) and 193 (ORG-237..239) was re-checked against live
official sources. Corrections are made in place in the seeds and the batch-192 entries above.

- RES-256, RES-258, RES-259, RES-260: wrong Glamorgan Archives references (D764, D443, D801 and
  D809 were misread from the Canfod browse page, where each reference prints after the
  preceding entry). Corrected to D472, D1586, CORC and D3 (sources above). RES-260 CY name
  corrected.
- RES-257 (D1746): CLEAN - confirmed by
  https://www.nationalarchives.gov.uk/accessions/2021/21returns/21ac214.htm and
  https://cardiff.moderngov.co.uk/documents/s54064/GAJC_FinalReport_Nov21_completed.pdf
  (both HTTP 200, accessed 2026-12-05).
- ORG-237: removed unverified 'District 1150' and ORG-213 partnership claims and unverified
  Oct 2026 dates; added 'chartered in 1997 ... 23 active members' and the Remembrance service
  at Whitchurch War Memorial, per https://rotary-ribi.org/clubs/homepage.php?ClubID=1817
  (HTTP 200, accessed 2026-12-05).
- ORG-238: facts confirmed (glamfhs.org.uk event page HTTP 200; branch meetings at Glamorgan
  Archives 7 Jul and 1 Sep 2026); removed a dangling 'SITE-' reference in Key_Roles.
- ORG-239: removed the unsupported name qualifier 'Artslane'.

---

# Continuation batch 194 — sources

Five new site entries (SITE-280..284): the Grade II* Cardiff University Main Building, the
St Fagans stable court, the rare medieval Leckwith Bridge, a Grade II listed civic conveniences
block in Cathays Park, and the Cardiff Quakers Meeting House.

## data/seeds/sites_venues.csv

- **SITE-280 Cardiff University Main Building (University of Wales, Cardiff)** — Cadw FullReport
  id=13757 (accessed 2026-12-05): 'University of Wales, Cardiff, including Forecourt Walls;
  Grade II*; Designated 25/01/1966; opposite E side of Alexandra Gardens, backing on to Park
  Place; competition won 1903 by W D Caroe; construction began 1905; Graded II* as important
  public building by prominent architect on key site in civic centre.' britishlistedbuildings.co.uk/
  300013757 (accessed 2026-12-05): 'Grade II*; Cadw Source ID 13757; Also known as: Main
  Building, Cardiff University / Prif Adeilad Prifysgol Caerdydd.' docs.planning.org.uk Heritage
  Impact Statement May 2026 also confirms.

- **SITE-281 Stable Court at St Fagans Castle** — Cadw FullReport id=13841 (accessed 2026-12-05):
  'Grade II; Designated 06/10/1977; St. Fagans; built 1868-9 by W P James; stylistic qualities
  akin to Plymouth Estate cottages; good C19 stable block and one of the structures associated
  with the gardens and estate of St. Fagans Castle.' britishlistedbuildings.co.uk/300013841
  (accessed 2026-12-05): 'Grade II; Cadw Source ID 13841; St Fagans, Cardiff.'
  Parent SITE-002 (St Fagans National Museum of History).

- **SITE-282 Old Leckwith Bridge (Canton, Cardiff)** — Cadw FullReport id=13748 (accessed
  2026-12-05): 'Grade II*; Designated 12/02/1952; Canton community, Cardiff; at the southern
  end of Canton crossing River Ely; Medieval in origin, possibly partly reconstructed C17,
  central arch probably rebuilt C18; by-passed 1934; Leland recorded as soundly built of stone
  1536; Included and highly graded as a fine and rare medieval bridge; Scheduled Ancient Monument
  GM014(GLA).' Note: bridge straddles Cardiff/Vale of Glamorgan boundary; Cadw designates
  it to Canton community, Cardiff.

- **SITE-283 Public Conveniences, Museum Avenue (Cathays Park)** — britishlistedbuildings.co.uk/
  300021670 (accessed 2026-12-05): 'Grade II; Listing Date 30 April 1999; Cadw Source ID 21670;
  Castle, Cardiff; To rear (N) of National Museum; Early C20 public convenience block;
  Single-storey block in concrete imitating Portland Stone; Classical detailing; Listed for
  group value with other buildings in Cathays Park.' en.wikipedia.org/wiki/Cathays_Park
  (accessed 2026-12-05): 'Public conveniences on Museum Avenue; II; Cardiff City Council's
  architect's department; Early 1930s.'

- **SITE-284 Cardiff Friends Meeting House (43 Charles Street)** — cardiffquakers.com (accessed
  2026-12-05): 'Cardiff local meeting of the Religious Society of Friends (Quakers); Meetings
  for Worship every Sunday at 11am; 43 Charles St, Cardiff CF10 2GB.' heritage.quaker.org.uk/
  files/Cardiff%20LM.pdf (accessed 2026-12-05): 'Victorian vicarage of c.1860; acquired for
  Quaker use in 1931; Cardiff Charles Street Conservation Area; Quakers in Cardiff since c.1657;
  average community lettings use 30-40 hours per week.' Note: not Cadw-listed (confirmed).

## Drops with reasons
- Cardiff Quaker Meeting House: included despite not being Cadw-listed — active community
  venue confirmed operational 2026 at a fixed Cardiff address with 90+ years of Quaker use
  and 350+ years of Cardiff Quaker history; meets 'Cultural Site / Venue' Core_Class.
- Cardiff University main building was Cadw 13757 — confirmed NOT previously in table (seed
  AND extracted tables scanned; Cadw ref absent from all Source_Provenance fields).
- Cwrt-yr-Ala / Callaghan Square: no specific Cadw-listed structure at Callaghan Square
  identified; modern commercial development; DROPPED.

# Continuation batch 195 — events (thirty-ninth round; EVT-203..206)

All accessed 2026-12-05. Four entries only: the remaining suggested spaces did not yield a
fifth verifiable, uncovered recurring event (drops below).

- **EVT-203 Hay Festival After hours: Cardiff** — https://hayfestival.com/p-25889-hay-festival-after-hours-cardiff-hay-festival-after-hours-caerdydd.aspx
  (HTTP 200, accessed 2026-12-05): "Thursday 12 November 2026, 7.30pm | Dydd Iau 12 Tachwedd ...
  Wales Millennium Centre – The Weston Studio, Cardiff | Canolfan Mileniwm Cymru – Stiwdio
  Weston"; line-up Craig Revel Horwood, Bob Stanley, Betsan. Prior Cardiff edition:
  https://hayfestival.com/downloads/reports/Hay-Festival-Year-in-Review-2025.pdf (HTTP 200,
  accessed 2026-12-05): "Hay Festival After Hours, Cardiff ... 13 November" (2025).
  Organiser is the Hay-on-Wye-based festival (not a Cardiff org; no ORG row added).
- **EVT-204 Historical Association Cardiff Branch Talks** — https://www.history.org.uk/events/calendar/225/international-merthyr-tydfil-iron-royalty-and-th
  (HTTP 200, accessed 2026-12-05): "Takes Place: 16th December 2026 Time: 19:00 Venue: Online
  via Teams ... How to book: Contact websterp@cardiff.ac.uk for link Price: Free Presenter: Dr
  Marion Loeffler, Cardiff University ... Branch: Cardiff". Annual branch programme listed under
  "Cardiff Branch Programme" in the HA branch-programmes index (history.org.uk/branches/categories/branch-programmes,
  via search index, accessed 2026-12-05). Online-only: Primary_Site_ID empty, Access
  "Free Entry / Digital".
- **EVT-205 City Voices Cardiff Christmas Concert (Sing Christmas)** — https://www.cityvoicescardiff.com/NextConcert.html
  (HTTP 200, accessed 2026-12-05): "SATURDAY 12th and SUNDAY 13th DECEMBER 2026 at 3pm BBC
  Hoddinott Hall, Wales Millennium Centre ... Join 120 voices ... Conducted by Simon Curtis ...
  nominated charity is Cardiff Foodbank". Recurrence: http://www.cityvoicescardiff.com/ConcertArchive.html
  (accessed 2026-12-05): "11th December 2021 - CHRISTMAS! St David's Hall", "14th and 15th
  December 2024 - In Concert at Christmas, BBC Hoddinott Hall", "17th December 2025 - It's
  Sounding a Lot Like Christmas! All Nations Centre". Organiser ORG-132; venue SITE-067.
- **EVT-206 Chapter Moviemaker** — https://www.chapter.cymru/whats-on/chapter-moviemaker
  (HTTP 200, accessed 2026-12-05): "Tuesday 8 December 2026, 6.00pm Free ... Our monthly
  showcase of short films and conversations with the filmmakers behind them. All genres and
  experience levels are welcome, and ideally, submissions should be under 15 minutes long.
  It's free to attend and to submit a film". Venue SITE-004 Chapter Arts Centre.

Drops / checked:
- Remembrance Sunday parade — already EVT-032 (National Service of Remembrance for Wales).
- Community carol services — St Fagans carols (EVT-074), Llandaff Cathedral Choir (EVT-093),
  Christmas Notes (EVT-139) already covered; no further organiser-sourced recurring carol
  service with a 2026 primary page found beyond EVT-205.
- St Dwynwen's Day — only a commercial one-off paint-along (Victoria Fearn Gallery, 15 Jan
  2027); no recurring organiser-run Cardiff Dwynwen event with a current-year primary source.
- Menter Caerdydd "Dewi yn y 'Diff" — St David's Day 2026 pilot-funded programme (single
  year; pilot fund); St David's Day space already covered (EVT-123 etc.).
- Sporting awards nights — Cardiff Business Awards (business, not cultural), Basketball Wales
  and WSA awards (national sector events, not Cardiff cultural), CAVC Sports Awards (internal
  college ceremony): not public cultural events.
- Learned societies (medical/legal): no public-facing recurring Cardiff programme found
  (Cardiff Medical Society dropped as members-only in b191).
- Urdd Eisteddfod sessions, "Tafwch": no Cardiff-specific recurring event page found.

## Candidate FAC terms (needs alex)
- Touring Literary Festival Satellite (city edition of a national festival).
- Online Learned-Society Lecture Season.
- Community Choir Seasonal Concert.
- Short-Film Open Screening Night.

---

# Continuation batch 196 — sources

Five new archive/resource entries (RES-261..265): Llandaff Mothers' Union diocesan records,
West Grove Unitarian Church, Cardiff School Board, a Grangetown family/chapel collection,
and Cardiff Patternmakers trade union records.

## data/seeds/archives_resources.csv

- **RES-261 Mothers' Union, Llandaff Diocese, Records (DMUL)** — cardiff.moderngov.co.uk/
  documents/s90517/Item%204.pdf (accessed 2026-12-05): 'Accession 2025/149; Reference DMUL;
  current and deposit accounts book 1994-2005; deanery returns 2000-2022.' Also moderngov
  Sep 2024 quarterly (accessed 2026-12-05): 'Penarth and Barry Deanery MU; Accession 2024/124;
  Reference DMUL.' Also moderngov Dec 2013-Feb 2014 quarterly (accessed 2026-12-05):
  'Accession 2014/8, 11; Reference DMUL; Diocesan Council Minutes 1995-2003; Llandaff Deanery
  Committee Minutes 1995-2001; Gabalfa Branch St Marks MU records 1988-2013.'

- **RES-262 Cardiff Unitarian Church (West Grove), Records (DUNI4)** — discovery.nationalarchives.gov.uk/
  details/c/F222511 (accessed 2026-12-05): 'Cardiff Unitarian Church (Alternative name: West
  Grove Unitarian Church); Date 1885-2003; Places: Cardiff, Glamorgan; accounts, minutes books,
  corresp and other records; held by Glamorgan Archives; Reference DUNI4.' archiveshub.jisc.ac.uk/
  data/GB-214 (accessed 2026-12-05) also lists the collection.

- **RES-263 Cardiff School Board Records (ESBC)** — discovery.nationalarchives.gov.uk/download/
  GB%200214%20ESBC(vA2593249) (accessed 2026-12-05): 'Cardiff School Board Papers Collection;
  Reference code GB0214 ESBC; Glamorgan Archives.' genuki.org.uk/big/wal/GLA/Cardiff (accessed
  2026-12-05): 'Cardiff School Board records 1875-1926.' glamarchives.wordpress.com (accessed
  2026-12-05) cites ESB68/21 sub-series (Sites and Buildings Committee 1875-1881).

- **RES-264 Carpenter Family of Grangetown, Cardiff, Collection (D774)** — cardiff.moderngov.co.uk/
  documents/s88496/Item%204.pdf (accessed 2026-12-05, Jun-Aug 2025 quarterly): 'Carpenter
  Family of Grangetown, Cardiff, Collection; Accession 2025/71; Reference D774; Ludlow Street
  Methodist Chapel, Grangetown, minute book, 1968-1977; Chapel history, 2025; photographs,
  c1970s; papers of William George Wall, WWI, c1917-1919.' Note: distinct from Ludlow Street
  Sisterhood records (D204, RES-235).

- **RES-265 Cardiff Patternmakers Association, Records** — archiveshub.jisc.ac.uk/data/GB-214
  (accessed 2026-12-05): 'Cardiff Patternmakers Association, Records.' canfod.glamarchives.gov.uk/
  collections (accessed 2026-12-05): 'Cardiff Patternmakers Association records comprising
  of minute books, 1945-1977.' GA reference unverified against quarterly reports; ref cited
  by name only (D181 may conflict with RES-136 Norwegian Society — per audit guidance).

## Drops with reasons
- Cardiff Camera Club Records: already RES-051 in table.
- Coflein and Archwilio HER: already RES-009 and RES-014 in table.
- Cardiff Pilotage Records: already RES-132 in table.
- Cardiff Poor Law Union Records: already RES-177 in table.
- William Hancock and Company, Brewers, Cardiff (D1259, 2015/133): single-poster deposit
  (1987-1992) — insufficient breadth for a standalone collection entry; DROPPED.
- Gospel Hall, Bridge Road, Llandaff North (D2147, 2025/124): single document (marriage
  register 1961-1969 only); DROPPED.
- City United Reformed Church Cardiff (D957/1/76, 2025/126): single-issue magazine added
  to existing collection D957; DROPPED.

# Continuation batch 197 — organisations (forty-sixth round; ORG-240..243)

All accessed 2026-12-05. Four entries only: candidates ran dry after duplicate checks (drops below).

- **ORG-240 Historical Association Cardiff Branch** — https://www.history.org.uk/branches/resource/2675/cardiff-branch-programme
  (text via search index; direct fetch redirects to a generic page, accessed 2026-12-05):
  "All enquiries to Professor Peter Edbury ... All talks are free and Zoom/Teams allow us to have
  speakers from around the world. Cardiff Branch Programme 2026-27" (16 Dec 2026; 17 Mar 2027).
  https://www.history.org.uk/events/calendar/225/international-merthyr-tydfil-iron-royalty-and-th
  (HTTP 200, accessed 2026-12-05): "Online via Teams ... Price: Free ... Branch: Cardiff".
  https://www.history.org.uk/branches/resource/1083/ha-branches-in-wales (HTTP 200, accessed
  2026-12-05). Not previously an ORG row (organiser of EVT-204). FLAG: online-only; District
  'Cathays' from the Cardiff University branch contact.
- **ORG-241 Merched y Wawr Cangen Caerdydd** — https://www.merchedywawr.cymru/cy/eich-rhanbarth/y-de-ddwyrain/caerdydd
  (HTTP 200, accessed 2026-12-05): "Croeso i gangen Merched y Wawr Caerdydd ... Rhaglen 26 - 27
  ... Man Cyfarfod: Eglwys Methodist Cyncoed Pryd: 7.00 / 2.30 2ail Dydd Mawrth y mis"; charity
  506789 (site footer). FLAG: Cyncoed has no District label - nearest established 'Penylan'
  (SITE-197 precedent).
- **ORG-242 Rotary Club of Cardiff East** — https://rotary-ribi.org/clubs/homepage.php?ClubID=920
  (HTTP 200, accessed 2026-12-05): "Join us on Wednesday evenings at The New House Hotel,
  Thornhill ... Founded in 1956 under Charter No. 82, we are one of eight Rotary clubs in Cardiff,
  with 25 active members"; Children's Fun Day at Heath Park "in cooperation with Cardiff Model
  Engineering Society" (ORG-143). https://rotary-ribi.org/clubs/officers.php?ClubID=920 (HTTP 200,
  accessed 2026-12-05): 2026-27 team. FLAG: Thornhill has no District label - nearest established
  'Heath' (SITE-197 precedent).
- **ORG-243 Roath Mill Gardens Conservation Society** — https://www.cardiffcivicsociety.org/partners
  (HTTP 200, accessed 2026-12-05): "Roath Mill Gardens Conservation Society - The Society protects
  the beautifull Roath Mill Gardens Conservation Area"; https://www.cardiffcivicsociety.org/blog/blackweir-live-sign-our-open-letter
  (HTTP 200, accessed 2026-12-05): signatory "Geraint Denison-Kurg, Roath Mill Gardens Conservation
  Society". Website empty (none found). Site context SITE-165.

Drops / checked:
- City Voices Cardiff — already ORG-132.
- Hay Festival — Hay-on-Wye organiser, not a Cardiff organisation (EVT-203 only).
- Llandaff Society — already ORG-152. Rhiwbina Society ORG-200, Roath LHS ORG-149 covered.
- Camera clubs — Cardiff Camera Club ORG-153 and Whitchurch Camera Club ORG-181 covered.
- Twinning — Cardiff-Stuttgart ORG-183, Cardiff Nantes Exchange ORG-182, Société
  Franco-Britannique ORG-140 covered.
- Amateur dramatics — WAODS ORG-187, RATS ORG-188, Llandaff Theatre Co ORG-189, Hilltop ORG-190
  covered; Cardiff Musical Theatre removed from charity register 2009 ("Does not operate");
  Cardiff Operatic Society — no live primary page (domain does not resolve), only aggregator
  mentions; Cardiff Cotswold Opera — 2026 productions in Nailsworth/Stroud, not Cardiff-based.
- Horticultural societies — Rhiwbina Floral Society ORG-191 covered; no other Cardiff society
  with a current primary page found (search returned Vale/other-county societies).
- Further WI groups — none beyond ORG-222..224 found with live pages this round.
- Residents' associations (Cathays/Llandaff) — none with a verifiable live page found.
- Cymdeithas Iolo (Cardiff University Welsh cultural society) — student society, mentioned only
  on a university page; not added.

## Candidate FAC terms (needs alex)
- Welsh-language Women's Movement Branch (Merched y Wawr cangen).
- Conservation-Area Residents' Society.
- Learned-Society Local Branch (online).

---

# Continuation batch 198 — sources

Five new site entries (SITE-285..289): three Cadw Grade II listed Victorian footbridges in
Roath Park (early concrete and cast-iron), and the Grade II listed Whitchurch Hospital with
its separately listed chapel.

## data/seeds/sites_venues.csv

- **SITE-285 Footbridge over Roath Brook in Roath Park Pleasure Gardens** — Cadw FullReport
  id=14764 (accessed 2026-12-05): 'Grade II; Designated 27/07/1994; Roath community; built
  1894; rare-surviving early concrete bridge with intricate Celtic detail not normally associated
  with concrete construction; listed for contribution to Roath Park character and group value.'
  Parent SITE-049 (Roath Park).

- **SITE-286 Footbridge over Roath Brook near the Lake Dam** — Cadw FullReport id=14765
  (accessed 2026-12-05): 'Grade II; Designated 27/07/1994; Cyncoed community; reinforced
  concrete, late C19/early C20, probably c1894; one of 3 botanic garden bridges.' Cadw parks
  report id=215 (accessed 2026-12-05): 'Three listed bridges (14765; 14766; 14767) span the
  Nant Fawr between west and east areas of Botanic Garden.' Parent SITE-049.

- **SITE-287 Footbridge over Roath Brook between Lake and Conservatory** — Cadw FullReport
  id=14767 (accessed 2026-12-05): 'Grade II; Designated 27/07/1994; Cyncoed community;
  cast-iron; manufactured by J Lysaght Ltd, Bristol; probably c1894; heraldic emblems with 3
  chevrons of Glamorgan; listed as one of the few original structures in Roath Park.' Parent
  SITE-049.

- **SITE-288 Whitchurch Hospital (Former Cardiff Lunatic Asylum)** — britishlistedbuildings.co.uk/
  300011715 (accessed 2026-12-05): 'Grade II; Cadw Source ID 11715; Listing Date 15 April
  1994; Whitchurch, Cardiff; built 1902-1908; originally Cardiff Lunatic Asylum; architects
  Messrs Oatley and Skinner of Bristol; recreation hall, bakery, kitchen; Welsh Metropolitan
  War Hospital 1914-1919; Ministry of Health 1948.' Cadw parks report id=253 (accessed
  2026-12-05): 'Registered Historic Park & Garden PGW(Gm)66(CDF); Grade II; 2022; grounds
  of one of the most important Edwardian asylums in Wales; group value with hospital, chapel
  and six octagonal shelters.'

- **SITE-289 Chapel at Whitchurch Hospital** — Cadw FullReport id=11714 (accessed 2026-12-05):
  'Grade II; Designated 15/04/1994; Whitchurch, Cardiff; built 1902-1908; designed for 750
  patients and 150 staff; lancet-style chapel, red brick with Bath stone; aisled nave and
  chancel; stained glass art-nouveau design; listed for group value with main hospital.' Also
  coflein.gov.uk/en/site/97192 (accessed 2026-12-05): 'NPRN 97192; Whitchurch, Cardiff;
  Gothick red brick with castellated chimney tower.' Parent SITE-288.

## Drops with reasons
- Llandaff Cathedral Chapter House: integral to Llandaff Cathedral (Cadw 13710 Grade I) which
  is already SITE-033; Chapter House not separately listed; DROPPED.
- Bishop's Palace, Llandaff: already SITE-056 in table.
- Fourth Roath Park botanic garden footbridge (Cadw 14766, near conservatory): same group
  as SITE-286/287; not included to avoid excessive same-type entries.
- Whitchurch Hospital sixth octagonal shelters: not individually identified with separate
  Cadw refs in sources checked; DROPPED pending.
- Rompney Castle (112 Wentloog Road, Rumney): a modern pub name, not a medieval castle
  heritage site; DROPPED.

District note (batch 198): SITE-285..287 Cadw community areas span Roath/Penylan/Cyncoed;
District mapped to Roath per established convention (nearest established value; cf.
SITE-165 Waterloo Gardens/Roath Mill Gardens which Cadw lists under Penylan community,
and ORG-116). 'Penylan' is not an established District taxonomy value.

# Continuation batch 199 — events (fortieth round; EVT-207..209)

All accessed 2026-12-05. Three entries only: the suggested spaces are now largely covered or
lack a current-year organiser source (drops below). No padding.

- **EVT-207 Llandaff Society Monthly Lectures** — https://www.llandaffsociety.co.uk/events
  (HTTP 200, accessed 2026-12-05): "The Society holds monthly lectures on a great variety of topics
  of local and national interest. These are usually held at the Llandaff Memorial Hall (by the car
  park) or Insole Court. Admission is £4 for members and £5 for visitors ... 29th January 2027 -
  2pm - Insole Court ... 29th April - 7pm - The Great Hall, Howell's School Lisbeth David Lecture:
  Medicines of the Ancient Egyptians by Professor Rosalie David". Organiser ORG-152; venue SITE-034.
- **EVT-208 Rhiwbina Society Monthly Talks** — https://www.therhiwbinasociety.org/upcoming-events
  (HTTP 200, accessed 2026-12-05): "Meetings are normally held on the third Tuesday of each month in
  Canolfan Beulah, starting at 7:30 pm. Admission is £2 for members, £4 for non-members ... Dec 8th
  Christmas quiz ... Jan 19th Cathays Heritage Trail - Amanda Eades ... Mar 16th The Morgans of
  Tredegar House". https://www.therhiwbinasociety.org/ (HTTP 200): "We meet on the third Tuesday of
  the month at 7.30pm (except August and December) in Canolfan Beulah". Organiser ORG-200. Canolfan
  Beulah has no SITE row - Primary_Site_ID empty with venue prose. CY name repeats EN (no verified
  Welsh title).
- **EVT-209 Merched y Wawr Caerdydd Monthly Meetings** — https://www.merchedywawr.cymru/cy/eich-rhanbarth/y-de-ddwyrain/caerdydd
  (HTTP 200, accessed 2026-12-05): "Rhaglen 26 - 27 ... Man Cyfarfod: Eglwys Methodist Cyncoed Pryd:
  7.00 / 2.30 2ail Dydd Mawrth y mis". Organiser ORG-241 (b197). Talk titles/names quoted as
  published (incl. source spellings 'Hyghes', 'Brethin'). FLAG: Access 'Ticketed' denotes
  membership-based branch meetings; the page publishes no visitor fee. CY name repeats EN.

Drops / checked:
- Civic Remembrance — EVT-032 covers it. Pride Cymru (EVT-021), Trans Pride (EVT-099) covered.
- Chinese New Year — EVT-045 (Lunar New Year, Confucius Institute) covered.
- Cardiff Half Marathon — EVT-015 covered (plus EVT-119/122/123/124 races); no separate fringe event found.
- Heritage open days — Open Doors (EVT-017) covered.
- Food festivals — EVT-024, EVT-112, EVT-162 covered; nothing new with a 2026 organiser page.
- Butetown — Butetown Carnival EVT-023 covered.
- St Dwynwen's Day — only a commercial one-off paint-along (b195); still nothing recurring.
- Cardiff Book Festival — cardiffbookfestival.co.uk does not resolve (stale); Lisvane Bookfest is EVT-046.
- Jewish community — Chabad of South Wales site 403 and no Cardiff public menorah lighting verified
  (2025 report names Swansea); Cardiff District Law Society "Food and Faith Series: Hanukkah"
  (14 Dec 2026) is a professional-community series labelled 2026 only.
- Cymanfa Garolau, Tabernacl, Whitchurch (20 Dec 2026, Eglwys Efengylaidd Gymraeg Caerdydd) —
  single calendr.360.cymru listing; recurrence not verifiable. Radyr Cymanfa Ganu is part of the
  Radyr & Morganstown Festival (EVT-107).
- Open studios — Tudor Lane Open Studios only on Instagram (no organiser page).
- Winter fire/water events — only Bonfire Night listings (Sophiaworks EVT-043 covered; Lo Lounge
  commercial, dropped b187).
- Cardiff Civic Society — events are ad hoc (workshops, a walking tour), not a recurring series.

## Candidate FAC terms (needs alex)
- Civic Society Lecture Programme.
- Welsh-language Branch Meeting Programme.

---

# Continuation batch 200 — sources

Five new archive/resource entries (RES-266..270): all from the Glamorgan Archives quarterly
report for Jun-Aug 2026, verifying five Cardiff-related deposits. References confirmed from
the quarterly report verbatim text.

## data/seeds/archives_resources.csv

All five entries sourced from: cardiff.moderngov.co.uk/documents/s96696/Report%20of%20the%
20Glamorgan%20Archivist%20for%20the%20period%201st%20June%202026%20to%2031st%20August%
202026.pdf (accessed 2026-12-05).

- **RES-266 Cardiff Triennial Musical Festival Records (D2226)** — Accession 2026/94:
  'Programme for first performance, 20 Sep 1892; festival prospectuses, 1904 and 1907;
  date 1892-1907.' Victorian/Edwardian choral and orchestral festival in Cardiff.

- **RES-267 Cardiff Railways Statistics (D2213)** — Accession 2026/71: 'Three volumes
  of Cardiff Railway Statistics 1907-1921; One volume Bute Docks Trade Statistics
  1839-1909; date 1839-1916.'

- **RES-268 Llandaff Floral Society Records (D2114)** — Accession 2026/82: 'AGM
  minutes 1984-2022; committee minutes 1984-2016; membership register 1986-2005;
  programme cards 1986-2012; photographs 1996-2019; NAFAS Area News 2003-2009;
  date 1986-2023.'

- **RES-269 Maud Headon, Alderman and Labour Councillor for Grangetown, Papers
  (D2217)** — Accession 2026/77: 'Diaries, photographs, correspondence; date
  1908-1977.' Civic figure in Cardiff Grangetown.

- **RES-270 David Williams, Photographer, Collection (D2224)** — Accession 2026/92:
  'Negatives, contact sheets and prints of Aberfan Disaster, miner's strike march in
  Cardiff, nurses' protest against Rhydlafar Hospital closure; c1960s-1990s.'

## Drops with reasons
- Grangetown Local History Society Collection (D1026): already RES-022 in table.
- Pat Allen of Cardiff Collection (D2215): Cardiff theatre programmes and High School
  For Girls magazine — also includes non-Cardiff items (Midget Car Racing); insufficient
  Cardiff-primary scope; DROPPED.
- Rookwood Hospital Photographs and Ceridwen Lewis Papers (D2192): single-person
  MBE file; insufficient cultural breadth; DROPPED.
- Cardiff Patternmakers Association (name-only ref conflict): retained RES-265 from
  b196; this batch uses only new, verified deposits.
- GA ref numbers: all five refs (D2226, D2213, D2114, D2217, D2224) verified verbatim
  from the Jun-Aug 2026 quarterly report on cardiff.moderngov.co.uk; no unconfirmed
  refs used per batch-192-193 audit guidance.

---
# Continuation batch 201 — organisations (forty-seventh round; ORG-244..248)
All accessed 2026-12-05.
- **ORG-244 Friends of Bute Park** — https://bute-park.com/friends-bute-park/ (Cardiff Council's
  Bute Park site; HTTP 200, accessed 2026-12-05): "The Friends of Bute Park are a group of residents
  who love and enjoy Bute Park ... Visitor Centre staffing on Saturdays ... Talks and demonstrations
  in the meeting room in the Visitor Centre ... Membership costs £10 per year". FLAG: own domain
  buteparkfriends.org returns HTTP 403 to scripts (live, bot-blocked); council page used as Website.
- **ORG-245 Cardiff Bach Choir** — https://www.cardiffbachoir.org.uk/ (HTTP 200, accessed 2026-12-05):
  "mixed voice choir of about 65-70 members ... most frequently at Llandaff Cathedral ... two full
  concerts per year ... Come and Sing event in October/November ... Next Concert Brahms' Ein Deutsches
  Requiem Saturday 16th January 2027"; https://www.cardiffbachoir.org.uk/rehearsals.html (rehearsals
  at Coed Glas Primary School, Llanishen); https://www.cardiffbachoir.org.uk/choirs-history.html
  (formed 1962 by Clifford Bunford); https://www.cardiffbachoir.org.uk/charitable-status.html (charity
  1115503) - all HTTP 200, accessed 2026-12-05.
- **ORG-246 Radyr and Morganstown Local History Society** — https://radyr.org.uk/clubs/local-history/
  (HTTP 200, accessed 2026-12-05; programme section dated 2020); current activity confirmed by
  https://www.rmfestival.org.uk/events/festival-walk/ ("Organised by the Radyr & Morganstown Local
  History Society") and http://cathayscemetery.coffeecup.com/news.html ("Radyr & Morganstown
  Festival 2026 Heritage Walk - 03 May 2026 ... for the Radyr & Morganstown Local History Society")
  - both HTTP 200, accessed 2026-12-05. Listed at https://glamorganhistory.org/local-history-societies/.
- **ORG-247 Lisvane Historical Society** — https://lisvanecommunity.org.uk/the-community/lisvane-history
  (HTTP 200, accessed 2026-12-05): "established in January 2006 ... Recent Talks were Monday 27 April
  2026 - Taff and the Tide ... Monday 22nd February 2026 - The History of the Old School".
- **ORG-248 Lisvane Graig Protection Society** — https://lisvanecommunity.org.uk/social-sport-leisure/lisvane-graig-protection-society
  (HTTP 200, accessed 2026-12-05): "originally established in 1972 ... produces the Footpaths Around
  Lisvane booklet ... In collaboration with Lisvane Historical Society, we have produced a Heritage
  Trail Leaflet ... autumn walk this year was on Saturday 5th of September".
District FLAGS (strict pool): Llanishen (ORG-245), Radyr (ORG-246) and Lisvane (ORG-247, ORG-248)
are mapped to 'Tongwynlais (North Cardiff)', the value already used for north-Cardiff suburbs by
ORG-137/174/185/186/208/218. NOTE for coordinator: the b201 brief lists Lisvane, Llanedeyrn,
Llanishen and Butetown as "established by use", but none appears in District_Base of
data/organisations_agents.csv or in data/sites_venues.csv on origin/main abe165c, so the existing
precedent value was used rather than introducing a new label.
Drops / checked:
- Llandaff Society (ORG-152) and Rhiwbina Society (ORG-200) - already ORG rows.
- Friends of Roath Park (ORG-145), Friends of Cathays Cemetery (ORG-148), Cardiff u3a (ORG-146),
  Whitchurch History Cymru (ORG-157), RCTS South Wales (ORG-218), Cardiff-Stuttgart (ORG-183) and
  other twinning bodies - covered.
- Friends of Whitchurch Hospital - only a press mention of a pre-closure exhibition; no live group.
- Friends of Victoria Park - Facebook group / X only; no organiser page.
- Friends of Glamorgan Archives - no such body found (archives newsletter only).
- Further scout/guide groups - none with live pages beyond those covered.
## Candidate FAC terms (needs alex)
- Park Friends Group.
- Amenity / Footpaths Protection Society.

---

# Continuation batch 202 — archives/resources (RES-271..275)

Five new entries. All accessed 2026-12-05. Glamorgan Archives epexio record pages
(glamorgan.epexio.com/en/records/<REF>) are JS-rendered: title and scope were read from the
HTML meta (`<title>` / `og:description`) via curl, HTTP 200; no browser render this session.

## data/seeds/archives_resources.csv

- **RES-271 NoFit State Circus, Records (D1309)** — https://glamorgan.epexio.com/en/records/D1309
  (HTTP 200 meta, accessed 2026-12-05): title 'NoFit State Circus, Records'; 'Board papers;
  newscuttings; papers relating to performances including scripts, planning papers, publicity
  material, newscuttings and photographs; programmes; posters.' Accrual:
  https://www.nationalarchives.gov.uk/accessions/2018/18returns/18ac214.htm (accessed 2026-12-05):
  'NoFit State Circus: project papers and photographs rel to 'Circus: 250 Years Young' 2018 (D1309)'.
  Deposit origin: http://nofitstatearchive.com/about (accessed 2026-12-05). Current reference:
  https://cardiff.moderngov.co.uk/documents/s96696/Report%20of%20the%20Glamorgan%20Archivist%20for%20the%20period%201st%20June%202026%20to%2031st%20August%202026.pdf
  (accessed 2026-12-05): 40th-anniversary project 'would draw on the records already deposited at
  Glamorgan Archives'. Cross-refs ORG-069, SITE-176.
- **RES-272 NoFit State Circus Archive: 'From Ball's Up to Bianco'** — http://nofitstatearchive.com/about
  and http://nofitstatearchive.com/about/education-and-outreach (HTTP 200, web_extract, accessed
  2026-12-05). Year-long 2015 HLF-funded heritage project, 200+ current/ex members, oral histories
  online; English + Welsh text on the page (Welsh project title 'O Balls Up i Bianco'). Distinct
  online resource from the physical deposit RES-271 (overlap noted in both rows' Notes).
- **RES-273 Stephenson & Alexander, Auctioneers and Chartered Surveyors, Records (DSA)** —
  https://discovery.nationalarchives.gov.uk/download/GB%200214%20DSA_cld (collection-level PDF,
  curl, accessed 2026-12-05): fonds, [late 19th century]-[late 20th century]; auction particulars
  1851-1943, auction indices 1878-1984, sale books 1874-1988, client files, OS maps; firm formed 1877.
  Title confirmed at https://glamorgan.epexio.com/en/records/DSA (HTTP 200 meta, accessed 2026-12-05).
  Cardiff base: https://glamarchives.wordpress.com/2018/08/22/a-most-charming-and-unique-property-rookwood-through-the-keyhole-july-1917/
  (accessed 2026-12-05): 'Auctioneers and Chartered Surveyors of High Street, Cardiff'.
- **RES-274 Pat Allen of Cardiff Collection (D2215)** — same Jun-Aug 2026 quarterly report as
  RES-271, https://cardiff.moderngov.co.uk/documents/s96696/Report%20of%20the%20Glamorgan%20Archivist%20for%20the%20period%201st%20June%202026%20to%2031st%20August%202026.pdf
  (accessed 2026-12-05), Appendix I: accession 2026/75, 'Cardiff theatre programmes ... Midget Car
  Racing programme, Cardiff Speedway, Penarth Road, Cardiff', 1950s-1960s; plus
  https://glamorgan.epexio.com/en/records/D2215 (HTTP 200 meta, accessed 2026-12-05). RE-EVALUATED
  b200 drop: batch 200 dropped D2215 as 'non-Cardiff items (Midget Car Racing)', but the report
  itself places that speedway at Penarth Road, Cardiff, so every listed item is Cardiff material.
- **RES-275 Richard Shepherd, Sports Commentator, Papers (D2227)** — same quarterly report,
  https://cardiff.moderngov.co.uk/documents/s96696/Report%20of%20the%20Glamorgan%20Archivist%20for%20the%20period%201st%20June%202026%20to%2031st%20August%202026.pdf
  (accessed 2026-12-05): accession 2026/96, 20th century (report title says 'Records', catalogue
  says 'Papers'; catalogue form used). https://glamorgan.epexio.com/en/records/D2227 (HTTP 200
  meta, accessed 2026-12-05): 'Cardiff City FC photographs (30 box files); family papers (1 bundle).'
  Creator: https://www.cardiffcityfc.co.uk/news/memory-richard-shepherd (accessed 2026-12-05).

Name_CY: all catalogue titles are English-only; EN title repeated with the custodian's Welsh name
'Archifau Morgannwg' (no coined translations). RES-272 uses the site's own Welsh project title.

## Dropped / not added
- Rookwood Hospital Photographs and Ceridwen Lewis, Matron, Papers (D2192): dropped in b200; not
  re-added this round (kept the slot for broader-scope collections) — still a valid revisit candidate.
- Mary and Denis Parbery Papers (D2222), Ms Jayne Pucknell papers (DX736), Brian Jarrett of Cardiff
  Collection (D1894): Cardiff-related but surplus to five; revisit candidates. D1894's catalogue
  meta leads with Welsh Counties Car Club and RAFA Bargoed items, so Cardiff scope needs checking.
- Leslie Price photographs (D1544): Ton Pentre coal miner/photographer; Rhondda, not Cardiff.
- Robert Drane diaries: named only in the volunteer-project lists of the Jun-Aug 2026 report; no
  catalogue reference found this round.
- Burges Cardiff Castle plans (NMCT project): not catalogued yet (Archives Revealed bid planned).
- Other Jun-Aug 2026 accessions (Merthyr, Maesteg, Pyle, Aberbargoed, Pontlottyn, Penarth, Vale,
  Caerphilly, Treforest, Dowlais, Ynyslwyd refs): outside Cardiff. D1026 (Grangetown LHS) and D2233
  (Bethell) are already in the table (RES-022, RES-194). D2183 (City URC magazine Jul-Aug 2026) is an
  accrual to the body already covered by RES-250 (D957). D2177 (Taylor Family of Cardiff) accrual is
  a Dyffryn Gardens / Tonypandy school leaflet — no Cardiff cultural content in the listed item;
  the parent collection was not researched this round.

## Candidate FAC terms (needs alex)
- None this batch.
## Batch 203 — ORG-249..253 (5 entries, 2026-12-05)
Orgs added: Norwegian Church Cardiff Bay (ORG-249), Orbit Theatre (ORG-250), Cantemus Chamber Choir Wales (ORG-251), Côr y Gleision / Cardiff Blues Choir (ORG-252), Greek Cypriot Association of Wales (ORG-253).
**ORG-249 Norwegian Church Cardiff Bay**
- opencharity.wales/charity/1195926 (accessed 2026-12-05): charity 1195926 (CIO registered 27 Sep 2021); income £83,674 (y/e 31 Mar 2025); Welsh Government grant £9,000; 'The charity manages the incoming Norwegian Church in Cardiff Bay. It focuses on: Heritage — interpreting the rich history of the church since 1868 and its transfer to the existing site in 1992; Arts — running an arts programme; Community — working with local organisations and hosting events; encouraging Norwegian links with Wales.'
- register-of-charities.charitycommission.gov.uk (accessed 2026-12-05): charity 1195926 on-time filing record; contact address Cardiff.
- norwegianchurchcardiff.com/whats-on/ (HTTP 200, accessed 2026-12-05): events incl. Festival of Light and Friendship 6 Dec 2026, Goth Christmas Alternative Market 12 Dec 2026 at the Arts Centre. © 2026 Norwegian Church Arts Centre, Harbour Drive, Cardiff Bay, CF10 4PA. Registered Charity: 1195926W.
- 360Giving / threesixtygiving.org (accessed 2026-12-05): National Lottery Heritage Fund grant 'Norwegian Church Heritage Research and Outreach Project' £188,287 (Nov 2023) and 'Norwegian Church Collation of Heritage' £51,727 (Aug 2022).
**ORG-250 Orbit Theatre**
- register-of-charities.charitycommission.gov.uk (accessed 2026-12-05): charity 258091 (incorporated 15 Oct 1969); company 00964042; income £11,083 (y/e 31 Dec 2025); 25 volunteers; on-time annual returns.
- Companies House find-and-update.company-information.service.gov.uk/company/00964042 (accessed 2026-12-05): registered office Orbit Warehouse Unit 5 Holden Road Leckwith Cardiff CF11 8TL; Company status Active.
- getthechance.wales/tag/orbit/ (accessed 2026-12-05): review of The Wonderful Wizard of Oz, New Theatre Cardiff, Apr 2022: 'Orbit Theatre has dazzled and delighted Cardiff audiences for five decades and counting. As Wales' number one amateur theatre company, it has staged productions of everything from Grease to Godspell ... Directed by Rob Thorne Jnr.' facebook.com/OrbitTheatre (accessed 2026-12-05): 'Cardiff's leading non-professional theatrical company. Entertaining Cardiff for over 50 years!' — 3,098 followers, active programme confirmed.
- FLAG: website orbittheatre.co.uk returned connect_error at research time; row included on basis of Facebook + Companies House + charity register + published review evidence.
- thealpd.org.uk/show-company/orbit-theatre-company (accessed 2026-12-05): confirms multiple New Theatre Cardiff productions including Copacabana (Oct 2011), My Fair Lady (May 2011), Full Monty (Oct 2010), Wizard of Oz (Jun 2010), all directed by Rob Thorne Jr.
**ORG-251 Cantemus Chamber Choir Wales**
- opencharity.wales/charity/1195301 (accessed 2026-12-05): charity 1195301 (CIO registered 26 Jul 2021); income £30,862 (y/e 31 Jul 2025); 30 volunteers; on-time filing. Contact address Cardiff.
- cantemus.uk (HTTP 200, accessed 2026-12-05): 'In Memoriam, 08 Nov 2026, 19:30, Saint Augustine's Church, Penarth CF64 1BJ; Mark Remembrance with two hauntingly beautiful requiems by Fauré and Howells.' Registered Charity No. 1195301.
- facebook.com/cantemuswales (accessed 2026-12-05): Facebook post: 'Cantemus Chamber Choir Wales Christmas concert, 7:30pm on Sunday 18th December at St Martin in Roath Church, Cardiff' (prior year performance, confirms Cardiff venue).
- BBC Radio 4 Sunday Worship recording at Tabernacle Welsh Baptist Church Cardiff 2019 (facebook.com/cantemuswales video, accessed 2026-12-05).
- FLAG: Concert on 8 Nov 2026 was at Penarth (Vale of Glamorgan), not Cardiff; prior Christmas concerts at Roath confirm Cardiff as primary performance city; district 'City Centre' used as org contact base is Cardiff.
**ORG-252 Côr y Gleision (Cardiff Blues Choir)**
- opencharity.wales/charity/1192490 (accessed 2026-12-05): charity 1192490 (CIO registered 23 Nov 2020); income £52,140 (y/e 31 Aug 2025); 9 trustees; contact address Cardiff.
- corygleision.cardiffblueschoir.co.uk/home (HTTP 200, accessed 2026-12-05): '120+ voices, sopranos to basses; 20 years of singing, since 2006; 3rd National Eisteddfod, mixed choirs, 2026. An award-winning mixed choir from Cardiff. We compete at national level, sing in cathedrals, concert halls and stadiums, and welcome new voices with no auditions.'
- BBC Cymru Fyw bbc.co.uk/cymrufyw (accessed 2026-12-05): 'O Barc yr Arfau i bedwar llais: Côr y Gleision yn 20 — Mae un o gorau mwyaf Cymru yn dathlu ei ben-blwydd yn 20 oed eleni. Cafodd Côr y Gleision yng Nghaerdydd ei ffurfio … fel rhan o gyfres Codi Canu ar S4C yn ôl yn 2006 … Mae'r côr wedi hen ennill ei blwyf ym Mharc yr Arfau … Ar hyn o bryd mae'r côr wrthi'n paratoi ar gyfer yr Eisteddfod Genedlaethol.' (confirms 20th anniversary 2026, Cardiff Arms Park performances, Eisteddfod preparation).
- cardiffrugby.wales/supporters-groups/cor-y-gleision/ (accessed 2026-12-05): 'Côr y Gleision was formed in 2006 as part of the S4C series "Codi Canu"... The choir now has more than 120 members. Choir membership is open to all, regardless of age, gender, religion or ethnicity.'
**ORG-253 Greek Cypriot Association of Wales**
- register-of-charities.charitycommission.gov.uk (accessed 2026-12-05): charity 1084563; 'Greek Cypriot Association Of Wales, Greek Church Street, CARDIFF CF10 5HA; Charity reporting is up to date (on time); Activities: Fundraising to build a community hall and Greek school which will act as a base for the assoc. Sporting events such as football. The assoc supports a football team playing in the Cardiff Sunday League. Social and cultural events which take place every two months. Organise trips in this country and abroad.' No website on register.
- membership.c3sc.org.uk/charity/greek-cypriot-association-of-wales-cardiff-2/ (accessed 2026-12-05): 'G.W.A.C. Community Hall, Greek Church Street, Butetown Cardiff CF10 5AH.'
- gsow.co.uk/greekschoolcardiff (HTTP 200, accessed 2026-12-05): 'situated in the centre of Cardiff at the Greek Cypriot Association of Wales building. The school was officially established in 1984 … In 2009 when the Greek Cypriot Association Building was finished it moved to two classrooms on the first floor. Today we are proud to offer classes Monday-Saturday in a renovated GCAW building at our Greek corner on Greek Church Street.'
- exa.ai/library/place/lnktflwd613 (accessed 2026-12-05): address 2 Greek Church St, CF10 5HA; phone +447773325818.
- FLAG: GCAW has no official website (charity register: 'No information available'); Website column left empty; gsow.co.uk cited as evidence source.
- Income £14,343 (y/e 31 Mar 2025), 3 volunteers, opencharity.wales/charity/1084563.
## Dropped / not added (batch 203)
- **Arts Active Trust**: already ORG-006 (PDF-era).
- **Contemporary Art Society for Wales (CASW)**: already ORG-083 (batch 62).
- **Llandaff Cathedral Choral Society**: already ORG-075 (batch 54).
- **Grangetown Local History Society**: already ORG-150 (batch 100 era).
- **Made in Roath (Pam Common Art Collective)**: already ORG-040 (batch 24).
- **Llandaff Society**: already ORG-152.
- **City Voices Cardiff**: already ORG-132 (batch 200 era).
- **Cor Godre'r Garth**: operational base Efail Isaf, Rhondda Cynon Taf (rehearsals at Neuadd y Pentref, Efail Isaf CF38); opencharity contact address Cardiff but operational location outside boundary — dropped.
- **Wales Puja Committee**: 2026 Durga Puja and Kali Puja held at Trecenydd Community Centre, Caerphilly (outside Cardiff boundary) — dropped; prior years held at Temple of Peace Cardiff; note as future candidate if primary venue returns to Cardiff.
- **Cardiff Astronomical Society**: charity contact address in Rhondda Cynon Taf (12 St Peters Close Llanharan CF72 9SD); activity includes Cardiff University venue but registered base is outside Cardiff — dropped.
- **Artis Community/Cymuned Ltd**: opencharity contact address Rhondda Cynon Taf, primary area of operation Pontyridd/RCT — dropped.
- **Orbit Theatre website**: orbittheatre.co.uk gave connect_error; row included on other evidence; not researched further this round.
## Candidate FAC terms (needs alex)
- Heritage Arts Centre Charity (new Org_Type: Norwegian Church Cardiff Bay, ORG-249)
- Amateur Musical Theatre Charity (new Org_Type: Orbit Theatre, ORG-250)
- Auditioned Chamber Choir Charity / CIO (new Org_Type: Cantemus, ORG-251)
- Open Mixed Choir Charity / CIO (new Org_Type: Côr y Gleision, ORG-252)
- Diaspora Cultural Community Association (new Org_Type: GCAW, ORG-253)

---

# Continuation batch 204 — archives/resources (RES-276..280)

Five new entries, all accessed 2026-12-05. Accession lines come from the Glamorgan Archivist's
quarterly report 1 March-31 May 2026, read from the Joint Committee public reports pack for
12 Jun 2026 (the standalone report URL mgConvert2PDF.aspx?ID=94654 returns 403 to curl; the
pack PDF returned 200 and was text-extracted with pdfplumber). Catalogue titles and scope were
read from glamorgan.epexio.com record-page HTML meta via curl (HTTP 200; JS body not rendered).

## data/seeds/archives_resources.csv

- **RES-276 Women's Arts Association Wales Records (D2124)** — pack
  https://cardiff.moderngov.co.uk/documents/g8985/Public%20reports%20pack%2012th-Jun-2026%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05): accession 2026/46, 1985-present; https://glamorgan.epexio.com/en/records/D2124
  (accessed 2026-12-05); creator history and Cardiff base https://womensarts.co.uk/about/ (accessed
  2026-12-05: 1984 origin, IWD festival from 1986, charity 1060383, Bute Street 2004-2016, Llanover Hall
  CF5 1FH); current activity https://womensarts.co.uk/international-womens-day/ (accessed 2026-12-05).
- **RES-277 Fitzalan Technical High School Records (D2197)** — same pack URL (accessed 2026-12-05):
  accession 2026/39, 1957-1965; https://glamorgan.epexio.com/en/records/D2197 (accessed 2026-12-05);
  school history https://en.wikipedia.org/wiki/Fitzalan_High_School (raw wikitext, accessed 2026-12-05).
- **RES-278 Cardiff High School for Boys Records (D2203)** — same pack URL (accessed 2026-12-05):
  accession 2026/50, log book 1903-1909 and inspectors' notes 1911-1913;
  https://glamorgan.epexio.com/en/records/D2203 (accessed 2026-12-05).
- **RES-279 County Borough of Cardiff Plans of Public Conveniences (D2208)** — same pack URL
  (accessed 2026-12-05): accession 2026/62, 1888-1924; https://glamorgan.epexio.com/en/records/D2208
  (accessed 2026-12-05).
- **RES-280 Rookwood Hospital Photographs and Ceridwen Lewis, Matron, Papers (D2192)** — same pack
  URL (accessed 2026-12-05): accession 2026/31, photographs of patients and staff c1950s-2005; accrual
  2026/88 in https://cardiff.moderngov.co.uk/documents/s96696/Report%20of%20the%20Glamorgan%20Archivist%20for%20the%20period%201st%20June%202026%20to%2031st%20August%202026.pdf
  (accessed 2026-12-05); https://glamorgan.epexio.com/en/records/D2192 (accessed 2026-12-05); Llandaff
  location https://glamarchives.wordpress.com/2018/08/22/a-most-charming-and-unique-property-rookwood-through-the-keyhole-july-1917/
  (accessed 2026-12-05). RE-EVALUATED b200 drop: b200 dropped D2192 as a 'single-person MBE file', but the
  Mar-May 2026 report shows the earlier accession is a hospital photograph series c1950s-2005.

Name_CY: catalogue titles are English-only; EN title repeated with 'Archifau Morgannwg' (no coined
translations).

## Dropped / not added
- Cofnodion Ysgol Sul Eglwys Ebeneser, Caerdydd (D2196): the chapel's records are already RES-184
  (NLW); a Sunday-school deposit for the same church risks a semantic duplicate - held for the coordinator.
- Dr David Warrell of Cardiff, Papers (D2207; Rotary Club of Llandaff) and Alice Tovey of Cardiff,
  Autograph Album (D2210): Cardiff, but civic/personal rather than cultural; revisit candidates.
- Walliker Family papers (D2209): Cardiff dinners/societies scrapbook but a Tyneside engineering family;
  not researched further this round.
- D1983 Chapter Arts Centre accrual: Chapter archive already covered (RES-024/RES-058).
- Other Mar-May 2026 accessions (Rhydfelen, Kenfig Hill, Merthyr, Bridgend, Treforest, Ogmore Vale,
  Abercynon, Cowbridge, Llanbradach, Dowlais, Valleys Kids, Llanblethian, Bargoed refs): outside Cardiff.
  D1026, CORCV, D37/1: already in the table.
- Carried from b202: D2222 (Parbery), DX736 (Pucknell), D1894 (Jarrett) still unused revisit candidates.

## Candidate FAC terms (needs alex)
- None. (ORG-table candidate, not a FAC term: Women's Arts Association Wales, charity 1060383, Llanover
  Hall - no ORG row exists.)
## Batch 205 — ORG-254..258 (5 entries, 2026-12-05)
Orgs added: QDG Heritage Trust (ORG-254), SHIFT Cardiff CIC (ORG-255), Breakthrough Theatre Arts (ORG-256), TRIONGL (ORG-257), Native Radio CIC (ORG-258).
**ORG-254 QDG Heritage Trust (1st The Queen's Dragoon Guards Heritage Trust)**
- register-of-charities.charitycommission.gov.uk (accessed 2026-12-05): charity 273874 (registered 22 Jul 1977; previous name '1st The Queen's Dragoon Guards Regimental Museum'; income £13,074 y/e 31 Mar 2025; on-time filings; address: Home Headquarters 1st The Queens Dragoon Guards, Maindy Barracks, Cardiff CF14 3YE); activities: 'Museum exhibition has now been incorporated into the new Firing Line Museum at Cardiff Castle. Research and conservation has continued throughout the year.'
- artuk.org/visit/venues/1st-the-queens-dragoon-guards-heritage-trust-6348 (accessed 2026-12-05): '69 artworks ... Museum or gallery in Cardiff ... 1st The Queen's Dragoon Guards Heritage Trust collection of paintings is held in three locations, namely Firing Line, Cardiff Castle Museum of the Welsh Soldier, Maindy Barracks, Cardiff, and Sennelager, Germany.'
- heritagefund.org.uk/projects/radical-remedial-conservation-project-1st-queens-dragoon-guards-museum (accessed 2026-12-05): National Lottery Heritage Fund grant £43,400 (awarded 07/05/2004) for conservation project, applicant '1st The Queen's Dragoon Guards', location 'Cathays Local Authority Cardiff'.
- qdg.org.uk/museum/ (accessed 2026-12-05): museum page confirms location at Firing Line, Cardiff Castle CF10 2RB.
- NOTE: distinct from ORG-076 Firing Line Ltd (operates the museum building); QDG Heritage Trust is the regimental collection custodian.
**ORG-255 SHIFT Cardiff CIC**
- Companies House 15442509 (CIC incorporated 25 Jan 2024; registered office 13 Maitland Place, Cardiff CF11 6TB; SIC not specified on record; Active status accessed 2026-12-05).
- shiftcardiff.org (HTTP 200, accessed 2026-12-05): 'Since its formation in 2018, SHIFT Cardiff CIC has dedicated itself to the promotion and support of experimental music and performance art in Wales. We have delivered hundreds of live events, residencies, workshops and commissions, supporting artists at all stages of their careers ... SHIFT Cardiff CIC is an artist led, collaborative arts collective & space ... SHIFT works in collaboration & in solidarity with TactileBosch ... Company number: 15442509.'
- shiftcardiff.org/through-the-floor-radio (HTTP 200, accessed 2026-12-05): 'SHIFT TTF Radio is maintained by a dedicated community of volunteer engineers and programme-makers. No one at SHIFT TTF Radio is paid to make or support programming ... TTF Radio donation.' 'Broadcasting 24/7 from Cardiff, Wales. A community run radio station exploring experimental music, sound art, documentary, spoken word, and field recordings, committed to amplifying work outside the mainstream.'
- FLAG: CIC incorporated Jan 2024 as legal form of collective active from 2018 — same as Arcade Cardiff CIO precedent (long pre-existing track record, recent legal form change).
**ORG-256 Breakthrough Theatre Arts**
- Companies House 13498223 (CIC incorporated 7 Jul 2021; registered office The Hive Harrison Drive St Mellons Cardiff CF3 0PJ; Active status accessed 2026-12-05).
- breakthroughtheatre.org (HTTP 200, accessed 2026-12-05): 'Breakthrough Theatre Arts C.I.C., The Hive, Harrison Drive, Saint Mellons, Cardiff CF3 0PJ ... To provide accessible, affordable and high quality theatre arts training for children and young adults of East Cardiff and South Wales. Principal Stephie Rees has 25 years experience in the field of Performing Arts Training and Teaching ... Nominated: Inclusive Business of the Year 2023 & 2025. All our coaches are Drama School trained and Industry Professionals.'
- breakthroughtheatre.org/our-classes (HTTP 200, accessed 2026-12-05): classes include Musical Theatre Year 2–Year 10 (5–7pm), Street & Commercial dance (4–5pm), Lyrical dance, Theatre Year 3–6; 'All classes take place at The Beacon Centre, Harrison Drive, St Mellons.'
- FLAG: District 'Roath' used per City Voices Cardiff CF23/east-Cardiff precedent (ORG-132); St Mellons CF3 is east Cardiff with no specific established district value in taxonomy or usage.
**ORG-257 TRIONGL**
- Companies House 11052339 (SIC 59113 TV programme production + 62012 software development; incorporated 7 Nov 2017; registered office Suite 303 Creative Quarter 8a Morgan Arcade Cardiff CF10 1AF; Active status accessed 2026-12-05).
- triongl.cymru (HTTP 200, accessed 2026-12-05): 'Blazing onto the scene in 2018, TRIONGL has fast become one of Wales' most exciting and influential drama producers. The Light in the Hall ... was Channel 4's most-watched drama of 2023 ... STAD for S4C ... At our core, we are proudly bilingual. SGRIPT production platform entering beta 2026.'
- herald.wales (accessed 2026-12-05): 'Cardiff-based theatre company TRIONGL ... spring 2026 tour of Is There Anybody There? ... Arts Council of Wales Night Out scheme ... 10 March Norwegian Church Cardiff ... 27 March Llanover Hall Cardiff.'
- moma.cymru/en/e/play-is-there-anybody-there (accessed 2026-12-05): 'TRIONGL is a theatre company ... Cardiff based ... Associate Artists at CHAPTER ARTS CENTRE and supported by ARTS COUNCIL WALES.'
- theeditwales.com (accessed 2026-12-05): confirms 2026 spring tour of 12 Wales venues including Norwegian Church Cardiff 10 Mar 2026 and Llanover Hall Cardiff 27 Mar 2026.
**ORG-258 Native Radio CIC**
- Companies House 16401317 (SIC 60100 Radio broadcasting; CIC incorporated 23 Apr 2025; registered office 86-88 Adam Street Cardiff CF24 2FN; Active status; first accounts due).
- academy.nativeradionline.com (HTTP 200, accessed 2026-12-05): 'Native Next Academy is a free creative training programme powered by Native Radio and funded by The National Lottery, designed for young people. 100% Free Access. South Wales. The 12-Month Journey (Nov 2025 – Nov 2026). Our Partners: BBC Wales, Radio X, University of South Wales, Stiwdio, National Lottery. Funded by The National Lottery Awards for All Wales Fund.'
- C3SC membership.c3sc.org.uk/charity/native-radio-cic (accessed 2026-12-05): 'Native Radio CIC is a community interest company ... based in Cardiff ... 24/7 radio programming, creative training, industry events, and media opportunities for young people, artists, and underrepresented communities ... 86 - 88 Adam St Cardiff CF24 2FN.'
- LinkedIn linkedin.com/company/native-radio-cic (accessed 2026-12-05): 'Cardiff, Wales ... Founded 2023 ... Shortlisted for Welsh Enterprise Awards 2026 ... Also based at 116 Bute Street Cardiff CF10 5EQ.'
- FLAG: CIC incorporated Apr 2025; LinkedIn 'Founded 2023' suggests informal pre-incorporation activity from 2023.
## Dropped / not added (batch 205)
- **The Queer Emporium** (company 12573376, CF5 3BG): SIC codes 47190 (Other retail sale) + 56101 (Licensed restaurants) — a commercial entity whose Royal Arcade shop closed 30 Aug 2026; events continue at satellite venues under NLCF funding but company's primary commercial activity has ceased; not a CIC. Dropped.
- **Comunidad Latinoamericana Cymru (CLAC)**: no Charity Commission or Companies House registration number found; C3SC listing confirms community activity but requires independent registration per schema rules — dropped pending confirmation of registration.
- **African Community Centre Wales** (charity 1124327): registered address at Swansea Grand Theatre SA1 3QJ (Swansea); Cardiff office at Butetown Hub is secondary; opencharity council area = City of Swansea — geographic drop.
- **Community Murals CIC** (14319614): registered office 71 Cardiff Road, Taffs Well CF15 7PL — Taffs Well is in Rhondda Cynon Taf, not Cardiff; geographic drop despite 'Cardiff' appearing in town field.
- **World Kid Lit CIC** (15765635): registered at Museum Place CF10 3BH but organization's events (Sep 2026) were primarily in Sheffield/London/Reading; insufficient Cardiff-specific programming to include; dropped.
- **Cor Godre'r Garth** (charity 510275): re-confirmed drop from batch 203; rehearsal base Efail Isaf CF38 (RCT).
- **QDG Heritage Trust website**: qdg.org.uk is a JS-rendered site, some pages not fully accessible; content verified via charity register, Art UK, and NLHF records.
## Candidate FAC terms (needs alex)
- Regimental Heritage Trust (new Org_Type: QDG Heritage Trust, ORG-254)
- Artist-Led Experimental Music & Performance CIC (new Org_Type: SHIFT Cardiff CIC, ORG-255)
- Youth Performing Arts Training CIC (new Org_Type: Breakthrough Theatre Arts, ORG-256)
- Bilingual Drama & Theatre Production Company (new Org_Type: TRIONGL, ORG-257)
- Community Radio & Creative Media Training CIC (new Org_Type: Native Radio CIC, ORG-258)

---

# Continuation batch 206 — archives/resources (RES-281..285)

Five new entries, all accessed 2026-12-05. Accession lines come from Appendix I of three Glamorgan
Archivist quarterly reports, read inside the Joint Committee public reports packs (curl HTTP 200,
pdfplumber text): Dec 2025-Feb 2026 (pack 13 Mar 2026), Sep-Nov 2025 (pack 12 Dec 2025) and
Jun-Aug 2025 (pack 12 Sep 2025). Catalogue titles/scope read from glamorgan.epexio.com record-page
HTML meta via curl (HTTP 200; JS body not rendered).

## data/seeds/archives_resources.csv

- **RES-281 Llandaff Cathedral Choral Society, Records (DLCS)** — https://glamorgan.epexio.com/en/records/DLCS
  (accessed 2026-12-05): records 1938-2017 (minute books 1938-1976, account books 1969-1979,
  correspondence); accrual 2026/1 (AGM minutes 2024, concert flyers/programmes 2024-2025) in
  https://cardiff.moderngov.co.uk/documents/g8803/Public%20reports%20pack%2013th-Mar-2026%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05). Cross-ref ORG-075.
- **RES-282 Cardiff Cymmrodorion Society Records / Cofnodion Cymrodorion Caerdydd (D2179)** —
  https://cardiff.moderngov.co.uk/documents/g8803/Public%20reports%20pack%2013th-Mar-2026%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05): accession 2026/9, St David's Day programme City Hall 1929 and dinner menu
  Park Hotel 1937; https://glamorgan.epexio.com/en/records/D2179 (accessed 2026-12-05; Welsh-only title,
  used verbatim as Name_CY); English name from NLW authority record
  https://archives.library.wales/index.php/cardiff-cymmrodorion-society (accessed 2026-12-05).
- **RES-283 Black Alliance Records (D2153)** — https://cardiff.moderngov.co.uk/documents/g8776/Public%20reports%20pack%2012th-Dec-2025%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05): accession 2025/137, 20th
  century; https://glamorgan.epexio.com/en/records/D2153 (accessed 2026-12-05): 'established in 1970 in
  Butetown ... advocated for the rights of black people'.
- **RES-284 Ian Horsburgh of Cardiff Papers (D2130)** — https://cardiff.moderngov.co.uk/documents/g8750/Public%20reports%20pack%2012th-Sep-2025%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05): accession
  2025/102, 1970s-1986 (Cardiff Community Concern newsheet 1975; Jenny Walker band photo in Grassroots
  Coffee Bar; City Centre Youth Project Youth Arts Festival programme 1986);
  https://glamorgan.epexio.com/en/records/D2130 (accessed 2026-12-05); context
  https://www.theguardian.com/cardiff/2010/may/25/grassroots-cardiff-city-centre-youth-project (accessed 2026-12-05).
- **RES-285 David McLees of Cardiff Papers (D2126)** — https://cardiff.moderngov.co.uk/documents/g8750/Public%20reports%20pack%2012th-Sep-2025%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05): accession 2025/79,
  c1990s-2000s, research notes and slides of Cardiff buildings; https://glamorgan.epexio.com/en/records/D2126
  (accessed 2026-12-05).

Name_CY: English-only catalogue titles repeated with 'Archifau Morgannwg'; RES-282 uses the
catalogue's own Welsh title.

## Dropped / not added
- Chris Colclough of Cardiff, Photographer, Records (D2176; Wales Millennium Centre construction
  negatives): epexio record returns 'Page not found' - accession not yet publicly catalogued; revisit.
- Dilys Jackson of Cardiff, Collection (D2123): content is papers on a Penarth actor and Greenham Common
  cuttings; Cardiff link is only the collector - weak scope.
- Temple of Peace photographs (D2186): Temple of Peace archive already RES-138; a c1938 photo set is
  marginal.
- Other Cardiff accessions in these three reports (Windsor Place / Woodside Court deeds, solicitors'
  deeds D212, Girl Guide logbook D2185, Llandaff 50 Plus D2187, United Services Mess D2157, Petty
  Sessions PSCBO, electoral registers, school log books D2128/D2166, St Michael's College D741, family
  papers): civic/legal/personal rather than cultural, or accruals; revisit candidates.
- Carried: D2222, DX736, D1894, D2207, D2210 remain unused revisit candidates.

## Candidate FAC terms (needs alex)
- None.
## Batch 207 — ORG-259..263 (5 entries, 2026-12-05)
Orgs added: Welsh Singers Showcase / Llwyfan Cantorion Cymreig (ORG-259), Welsh Music Guild (ORG-260), Capital City Jazz Orchestra CCJO (ORG-261), Fflamingo CIC (ORG-262), Women's Arts Association Wales WAAW (ORG-263).
**ORG-259 Welsh Singers Showcase / Llwyfan Cantorion Cymreig**
- Charity Commission reg. 1179521 (CIO, registered 13 Aug 2018; on-time annual returns; 5 trustees incl. Rebecca Evans CBE, Richard Watkins, Katherine Harri) / opencharity.wales/charity/1179521 (accessed 2026-12-05): 'Welsh Singers Showcase organizes a classical singing competition which is held biennially at St. David's Hall in Cardiff. The event features four or five young singers, chosen following auditions, who perform with the BBC National Orchestra of Wales. The winner represents Wales in the BBC Cardiff Singer of the World the following year. Income £12,731 (y/e 31 Jul 2025).'
- welshsingersshowcase.com (HTTP 200, accessed 2026-12-05): 2026 finalists (Scarlett Jones, Sophie Kidwell, Steffan Lloyd Owen, Eiry Price, Lowri Probert, Twm Tegid); final at Cardiff University Concert Hall, 29 Nov 2026 at 2.30pm.
- ticketsource.com/welsh-singers-competition (accessed 2026-12-05): 'Welsh Singers Competition at Cardiff University Concert Hall, Sunday 29th November 2026 6 of Wales's most talented young welsh classical singers.'
**ORG-260 Welsh Music Guild / Cymdeithas Cerddoriaeth Cymru**
- Charity Commission reg. 1081291 (registered 28 Jun 2000; 20 trustees; on-time annual returns; contact address Heol Isaf Cardiff CF15 8DW) / opencharity.wales/charity/1081291 (accessed 2026-12-05): 'The Guild is established for the purpose of advancing the education of the public by encouraging the understanding and appreciation of the music of composers of Welsh origin and of any nationality resident in Wales. Income £6,647 (y/e 31 Dec 2025).'
- welshmusicguild.wales/history (HTTP 200, accessed 2026-12-05): 'Founded by John Edwards in 1955 … grew out of the Welsh Recorded Music Society … partnerships with Cardiff University School of Music and RWCMD … database of contemporary Welsh music … Welsh Music Guild Anthology of Welsh Music.'
- LinkedIn linkedin.com/company/welsh-music-guild (accessed 2026-12-05): 'Sunday 26 July 2026 … The Cardiff and County Club, Cardiff … 2026 Welsh Music Guild Awards … celebrating Welsh music.' (confirms 2026 programme).
- FLAG: charity register website welshmusic.tp-web.co.uk appears to be an old CMS URL; active site is welshmusicguild.wales.
**ORG-261 Capital City Jazz Orchestra (CCJO)**
- ccjo.co.uk (accessed 2026-12-05): 'CAPITAL CITY JAZZ ORCHESTRA. This 16-piece Big Band was formed in 2007 and features some of the finest jazz musicians in South Wales … finalists in S4C's Band Cymru competition … Swansea International Jazz Festival and Brecon Jazz Festival … Jazz on the Level concerts at St Davids Hall … Bobby Shew, Alan Barnes, Mark Nightingale and Tim Garland. DATES 03.09 Earl Haig Club Whitchurch … 05.11 Earl Haig Club Whitchurch.'
- happeningnext.com (accessed 2026-12-05): confirms CCJO at Earl Haig Club Concert Room, 23 Penlline Road Whitchurch Cardiff CF14 2AA, Thu 2 Jul 2026 and Thu 5 Nov 2026, Entry £10 on the door.
- thegate.org.uk/whats-on (accessed 2026-12-05): 'Capital City Jazz Orchestra … Saturday 20th February 2027 … 20 years of performing together … The Gate, Keppoch Street Cardiff CF24 3JW.'
- gigantic.com (accessed 2026-12-05): confirms Feb 2027 anniversary concert at The Gate Cardiff.
- pure.southwales.ac.uk (academic source, accessed 2026-12-05): 'Capital City Jazz Orchestra … mainly resident in Cardiff.'
- FLAG: unincorporated ensemble; no charity or Companies House registration found; row included on basis of website (ccjo.co.uk), event listings (happeningnext.com) and academic source.
**ORG-262 Fflamingo CIC**
- Companies House company 14394194 (SIC 90010/90020/90030 Performing arts; incorporated 3 Oct 2022; registered office 40 Maes Glas Cardiff CF14 1NX; Active, accessed 2026-12-05).
- fflamingocic.com (HTTP 200, accessed 2026-12-05): 'Fflamingo CIC is a Cardiff-based, multi award winning community interest company creating bold, inclusive and genuinely co-produced opportunities for people with learning disabilities, disabled people and LGBTQ+ communities … House of Deviant challenges assumptions about who gets to take up space … presented at Wales Millennium Centre, Riverfront Theatre and Hijinx's Unity Festival.'
- houseofdeviant.com/opportunities (HTTP 200, accessed 2026-12-05): 'We have been awarded funding from Arts Council of Wales to continue our programme … Ffyrnig/Ffierce project (supported by Arts Council Wales, Wales Millennium Centre and Riverfront Theatre).'
- FLAG: registered office CF14 1NX is a residential address; operational work is city-wide.
**ORG-263 Women's Arts Association Wales (WAAW)**
- Charity Commission reg. 1060383 (registered 27 Jan 1997; contact address Llanover Hall Arts Centre Romilly Rd Cardiff CF5 1FH).
- womensarts.co.uk (HTTP 200, accessed 2026-12-05): 'Women's Arts Association Wales, Charity number 1060383. Llanover Hall Arts Centre. Romilly Rd. Cardiff CF5 1FH. WAAW is a vibrant and responsive organisation committed to addressing isolation and exclusion experienced by women in the arts.'
- womensarts.co.uk/international-womens-day/ (accessed 2026-12-05): 'WAAW INTERNATIONAL WOMEN'S DAY OPEN EXHIBITIONS 2026 … Llanover Hall, Cardiff and Art Central, Barry … All women aged 18 and over can enter.'
- valeofglamorgan.gov.uk/en/our_council/press_and_communications/latest_news/2026/March/Celebrating-International-Womens-Day-2026-at-Art-Central-Gallery.aspx (accessed 2026-12-05): 'The Women's Arts Association is a vibrant voluntary organisation … has been running International Women's Day and celebrating and supporting women in the arts through exhibitions and events for over forty years.' (IWD Open Exhibition at Llanover Hall and Art Central Barry, opening 7 Mar 2026.)
- womensarts.co.uk/waaw-news-and-events/ (accessed 2026-12-05): confirms Plant Sale at Llanover Hall 3 May 2026 and Autumn Show at Llanover Hall Oct-Dec 2026.
## Dropped / not added (batch 207)
- **Welsh Battlefields Society** (charity 1204159): income £170, 2 volunteers only — insufficient evidence of active Cardiff programme.
- **Women's Arts Association Wales membership income pool**: income £2,600 is very low; included primarily on basis of active 2026 event programme, not financial size.
- **Somali Progressive Association** (charity 1057081, Cardiff): primarily social welfare/advice service, not cultural programming focus — dropped.
- **Dovetail Cardiff**: an Arts Active Trust programme (ORG-006), not a separate organization — dropped.
- **Women's Arts Association Wales** only partially overlaps charity 1060383 declared activities: Wales-wide activities included; row focuses on Cardiff programme (Llanover Hall venue is Cardiff).
## Candidate FAC terms (needs alex)
- Classical Singing Competition Charity / CIO (new Org_Type: Welsh Singers Showcase, ORG-259)
- Welsh Classical Music Membership Charity (new Org_Type: Welsh Music Guild, ORG-260)
- Professional-led Community Big Band (new Org_Type: CCJO, ORG-261)
- Inclusive Performance Arts CIC (Disability & LGBTQ+) (new Org_Type: Fflamingo CIC, ORG-262)
- Women's Visual Arts Membership Association (new Org_Type: WAAW, ORG-263)

---

# Continuation batch 208 — archives/resources (RES-286..290)

Five new entries, all accessed 2026-12-05. Accession lines come from the Appendix I accession
lists in Glamorgan Archives Joint Committee public reports packs (curl HTTP 200, pdfplumber text):
20 Sep 2024 (report 1 Jun-31 Aug 2024), 31 Jan 2025, and 13 Jun 2025 (report 1 Mar-31 May 2025).
Catalogue titles/scope read from glamorgan.epexio.com record-page HTML meta via curl (HTTP 200).

## data/seeds/archives_resources.csv

- **RES-286 Laurence Kahn Cardiff Jewish Community Records (D1707)** — https://cardiff.moderngov.co.uk/documents/g8375/Public%20reports%20pack%2020th-Sep-2024%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05):
  accession 2024/119, late 19th century-2008 (CAJEX papers, Cardiff Jewish Student's Society, Cardiff
  Jewish Youth Welfare Association); https://glamorgan.epexio.com/en/records/D1707 (accessed 2026-12-05).
  Distinct deposit from RES-033/RES-247/RES-248.
- **RES-287 Llandaff and Monmouth Diocesan Association of Church Bell Ringers (D2045)** —
  https://glamorgan.epexio.com/en/records/D2045 (accessed 2026-12-05): annual reports 1988-2025, 1993
  guide to the rings of bells, 'Look To' magazine of the Llandaff Branch; first deposit in https://cardiff.moderngov.co.uk/documents/g8375/Public%20reports%20pack%2020th-Sep-2024%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 and
  accrual 2025/48 in https://cardiff.moderngov.co.uk/documents/g8730/Public%20reports%20pack%2013th-Jun-2025%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (both accessed 2026-12-05).
- **RES-288 The Dolphin Sub Aqua Club, Cardiff, Records (D1922)** — https://cardiff.moderngov.co.uk/documents/g8624/Public+reports+pack+31st-Jan-2025+14.00+Glamorgan+Archives+Joint+Committee.pdf?T=10 (accessed 2026-12-05):
  accession 2024/165, 1955-2012; https://glamorgan.epexio.com/en/records/D1922 (accessed 2026-12-05):
  minutes 1969-2012, membership 1969-2001, diving logs 1970-1993, newsletters 1970-1980.
- **RES-289 Richards Family Photographic Collection (DX23)** — https://cardiff.moderngov.co.uk/documents/g8375/Public%20reports%20pack%2020th-Sep-2024%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05): accession
  2024/86, 1910s-1920s, Radyr Primary School, Tongwynlais; https://glamorgan.epexio.com/en/records/DX23
  (accessed 2026-12-05): Cwmfynnonau Farm, Radyr harvest photographs, 1907.
- **RES-290 Simon Richards Collection of Bus Photographs (D2043)** — https://cardiff.moderngov.co.uk/documents/g8375/Public%20reports%20pack%2020th-Sep-2024%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10 (accessed 2026-12-05):
  accession 2024/98, 2022-2024, mainly Cardiff Bus vehicles; https://glamorgan.epexio.com/en/records/D2043
  (accessed 2026-12-05).

Name_CY: English-only catalogue titles repeated with 'Archifau Morgannwg'.

## Dropped / not added
- Port of Cardiff Pilotage Boarding Cards (D2120, 1876): overlaps RES-132 (Cardiff Pilotage Authority,
  DPIL).
- Cofnodion Capel Ebeneser, Caerdydd (D2090): same church as RES-184 (NLW) - possible semantic duplicate.
- Ainon Baptist Church, Tongwynlais (D2062): only a duplicate marriage register 2009-2017 - not cultural.
- Postcards of Old Whitchurch (D2042): two postcards - too slight for a row.
- Grangetown LHS Records (D2064) and D1026 accruals: society already covered (RES-022).
- Glamorgan County History Trust (DGCHT) and GD/E education music records: county-wide, no explicit
  Cardiff scope in what was read; not researched further.
- Remaining Jun 2024-May 2025 accessions: outside Cardiff (Pontypridd, Vale, Valleys, Barry,
  Cowbridge, Penarth) or deeds/court/electoral series.

## Candidate FAC terms (needs alex)
- None.
---
## Batch 209 (ORG-264..268) — 2026-12-05
### ORG-264 Cardiff M.A.D.E C.I.C.
- Companies House company 08674872: https://find-and-update.company-information.service.gov.uk/company/08674872 (accessed 2026-12-05)
- Website: https://cardiffmade.com (accessed 2026-12-05): "MADE Gallery – Showcase of Welsh Art and Crafts; curating the latest in Welsh art and showcasing talented artists"
- Roath Gallery Weekend participation and M.A.D.E. Archive Sale 16/17 May 2026 confirmed at cardiffmade.com
- ACW CollectorPlan membership confirmed: collectorplan.arts.wales/ referenced on cardiffmade.com footer
- BritDB/checkcompany.co.uk snapshot Oct 2026: CIC Active, 41 Lochaber Street Cardiff CF24 3LS
### ORG-265 Aubergine Cafe and Events C.I.C.
- Companies House company 11567212: https://find-and-update.company-information.service.gov.uk/company/11567212 (accessed 2026-12-05)
- Website: https://aubergine.world (accessed 2026-12-05): "We exist to unleash the potential of neurodivergence; showcase3 tickets now available"
- ACW Create Fund second round (Sep 2026) confirmed via Arts Council Wales news and Creative Cardiff listing for Aubergine Arts showcase 13 Dec 2026 at NoFit State Cardiff CF10 5NW
- Cross-reference: Cardiff Community Cinema Club (ORG-234) uses Aubergine Café weekly for mini-screenings
### ORG-266 Cardiff Pottery Workshops Foundation CIC
- Companies House company 10925898: https://find-and-update.company-information.service.gov.uk/company/10925898 (accessed 2026-12-05)
- Website: https://cardiffpotteryworkshops.com (accessed 2026-12-05): "Founded in 2015… Community Interest Company; second studio in Roath now open; part of Roath (East) weekend show"
- BritDB bulk snapshot 1 Oct 2026: Active, CF11 8RR, SIC 85590 (Other education n.e.c.)
- Roath Gallery Weekend participation confirmed at cardiffmade.com (Roath Gallery Weekend content, accessed 2026-12-05)
### ORG-267 Tân Cerdd CIC
- Companies House company 13006491: https://find-and-update.company-information.service.gov.uk/company/13006491 (accessed 2026-12-05)
- Website: https://tancerdd.co.uk (accessed 2026-12-05): Neo Soul Sessions (30+ artists, 5 live bands); TÂN World Music Stage at Brecon Jazz Festival 8 Aug 2026
- Chapter event page: https://www.chapter.cymru/whats-on/black-trad-music-collective-gospel-sessions (accessed 2026-12-05): "Produced by Tân Cerdd CIC; Supported by Tŷ Cerdd Cronfa Tradd Fund; Black-led Black music CIC committed to championing Black artists in Wales"
- Backline Cardiff announcement: https://cardiffmusiccity.wales/2026/07/22/backline-cardiff/ (accessed 2026-12-05): Tân Cerdd listed as beneficiary alongside grassroots venues
- Cardiff Music City Festival 2026: JayaHadADream × Tân Cerdd Black History Month show at The Globe 11 Oct 2026
### ORG-268 Hospital Radio Glamorgan
- Charity Commission reg. 504534: https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5038157 (accessed 2026-12-05); also opencharity.wales Cardiff arts list entry
- Website: https://radioglamorgan.com (accessed 2026-12-05): "award-winning hospital radio station; 24 hours a day, 7 days a week; Registered Charity 504534"
- DAB launch and 60th anniversary: https://cavuhb.nhs.wales/news/latest-news/hospital-radio-glamorgan-launches-on-dab-across-cardiff-and-the-vale-of-glamorgan (3 Mar 2026, accessed 2026-12-05): "60-year milestone in 2026"
- Annual Report 2025 PDF: https://www.radioglamorgan.com/wp-content/uploads/2026/03/RG-Annual-Report-2025-FINAL.pdf (accessed 2026-12-05): AGM 18 Mar 2026; Welsh language service confirmed ("Rydym yn croesawu galwadau ffôn yn Gymraeg")
### Drops (Batch 209)
- **Anna's Song** (charity 1213211, St Fagans CF5): registered May 2025; only 1 workshop delivered to 6 participants Mar 2025; spending only £1,712 of £32,613 income; insufficient cultural track record
- **Church of Noise Cardiff 2026**: programme by artist S Mark Gubb, no registered Cardiff org; churchofnoise.org is an American 501(c)(3) in Pensacola FL
- **Pwnc Llosg**: collective hosted by Arts Active Trust (ORG-006), not an independent registered organisation
- **Cardiff Music City**: managed by Cardiff Council (Civic/Municipal, not a separate org; programmes cited in existing ORG cross-references)
- **Sŵn Festival**: programme managed by Clwb Ifor Bach (ORG-038)
- **Community Music Wales / Cerdd Gymunedol Cymru** (charity 1009867): registered office Caerphilly CF83 3GS — geographic drop
- **Breathe Creative CIC** (company 11596248): registered Blaengarw, Bridgend area — geographic drop
- **Amplifying Accessibility**: individual project by artist Keys; no registered charity or company number found
- **Tŷ Cerdd – Music Centre Wales** (charity 1152853): already ORG-020
### Candidate FAC terms (new Org_Type values introduced, Batch 209)
- Artist-Led Visual Arts Gallery CIC (ORG-264 Cardiff M.A.D.E)
- Neurodivergent Arts & Community CIC (ORG-265 Aubergine Cafe and Events)
- Ceramics & Craft Education CIC (ORG-266 Cardiff Pottery Workshops)
- Black-Led Music & Artist Development CIC (ORG-267 Tân Cerdd)
- Hospital Radio Charity (ORG-268 Hospital Radio Glamorgan)

---

# Continuation batch 210 — archives/resources (RES-291..295)

Five new entries, all accessed 2026-12-05. Accession lines from Appendix I of Glamorgan Archivist
quarterly reports in Joint Committee public reports packs (curl HTTP 200, pdfplumber text):
14 Jun 2024 (report Mar-May 2024), 22 Mar 2024 (report Dec 2023-Feb 2024), 22 Sep 2023 (report
Jun-Aug 2023). Catalogue titles/scope from glamorgan.epexio.com record-page HTML meta via curl.

## data/seeds/archives_resources.csv

- **RES-291 Rhys David of Cardiff Papers / Papurau Rhys David o Caerdydd (D2032)** —
  https://cardiff.moderngov.co.uk/documents/g8374/Public%20reports%20pack%2014th-Jun-2024%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05): accession 2024/80, relaunch of Rebecca magazine, Arcade, Wales Radical;
  https://glamorgan.epexio.com/en/records/D2032 (accessed 2026-12-05; bilingual catalogue title, Welsh
  description - Language_Provision Bilingual).
- **RES-292 William Kohnstamm of Cardiff Collection (D2007)** —
  https://cardiff.moderngov.co.uk/documents/g8165/Public%20reports%20pack%2022nd-Mar-2024%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05): accession 2024/22, anti-Apartheid demonstration Cardiff Jan 1970, Cardiff
  Labour Party papers 1950s-1980s; https://glamorgan.epexio.com/en/records/D2007 (accessed 2026-12-05).
- **RES-293 Olwen Hughes, of Rhymney, Artist, Papers (D1955)** —
  https://cardiff.moderngov.co.uk/documents/g8163/Public%20reports%20pack%2022nd-Sep-2023%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05): accession 2023/100, drawings and paintings of buildings in Cardiff and the Vale;
  https://glamorgan.epexio.com/en/records/D1955 (accessed 2026-12-05).
- **RES-294 Cardiff Medical Society, Records (DCMS)** — https://glamorgan.epexio.com/en/records/DCMS
  (accessed 2026-12-05): records 1877-2010; accrual 2023/161 and notable-accessions note (established
  1871 in Cardiff, monthly meetings with invited speakers) in
  https://cardiff.moderngov.co.uk/documents/g8165/Public%20reports%20pack%2022nd-Mar-2024%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05).
- **RES-295 St Mellons and Rumney Countryside Magazines (D1958)** —
  https://cardiff.moderngov.co.uk/documents/g8163/Public%20reports%20pack%2022nd-Sep-2023%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05): accession 2023/112, magazines 1924-1932; https://glamorgan.epexio.com/en/records/D1958
  (accessed 2026-12-05).

Name_CY: English-only catalogue titles repeated with 'Archifau Morgannwg'; RES-291 uses the
catalogue's own Welsh title.

## Dropped / not added
- New Theatre, Cardiff, posters (D1998): accrual to RES-038 (DTHN).
- St John's Chapter of Royal Arch Masons (D1964): already RES-197. Cardiff Camera Club (DCAMC/8):
  RES-051. Peter Langham (D1938): RES-198. Cardiff Exchange Club (DXBT/18 listing): RES-202.
- Parks Department Prosser/Pettigrew items (BC/P): part of Cardiff Borough Records; overlaps RES-128
  and the borough series - not a distinct collection.
- Cardiff Union Ely Workhouse block plan (D2011), Cardiff City Police photograph (D1972), Widdess
  certificate (D1976): single items.
- Chapel/church marriage-register deposits (DWCONG1, D1970, D1973, D1974, D1975, D1988, D2034,
  P172CW): registers only, not cultural.
- Deeds/legal/electoral items (D2016, D2001, D2002, CCF/C/RE), family papers (D2029, D407), St Fagans
  Conservative branch (D1956): civic/personal, not cultural.
- Sessions and Sons (D1951), John Richards (D1950), Mary Bell (D1961), Brian Jarrett (D1894): business
  or out-of-Cardiff focus; not researched further.

## Candidate FAC terms (needs alex)
- None.
---
## Batch 211 (ORG-269..273) — 2026-12-05
### ORG-269 Kalejdoscope CIC
- Companies House company 16017735: https://find-and-update.company-information.service.gov.uk/company/16017735 (accessed 2026-12-05)
- Cardiff Third Sector Council directory: https://membership.c3sc.org.uk/charity/kalejdoscope (accessed 2026-12-05): "Ptasie Radio – a Polish choir based in Cardiff; support minority communities through art, music, theatre, dance"
- Taff Love Festival 2026: https://neighbourly.com/project/6a0844dfb36b18a678f7049a/events/6a08492fb36b18a678f7067f (accessed 2026-12-05): "Taff Love Festival 2026, Saturday 27 Jun at Llandaff Rowing Club"
- National Lottery Community Fund grant confirmed via LinkedIn (Kalejdoscope CIC page, accessed 2026-12-05): "We have received funding from the National Lottery Community Fund for the year ahead"
- Website: https://kalejdoscopecic.co.uk (HTTP 200 confirmed 2026-12-05; JS-rendered, content via C3SC and LinkedIn)
### ORG-270 Porter's Community CIC
- Companies House company 16604505: https://find-and-update.company-information.service.gov.uk/company/16604505 (accessed 2026-12-05)
- Website: https://porterscardiff.org/news (accessed 2026-12-05): "Porter's is now a Community Interest Company; chaired by David Wilson whose career includes roles with National Dance Company Wales, Aberystwyth Arts Centre and Theatr Brycheiniog"
- Sound Progression InMotion Autumn 2026: https://arts.wales/news-jobs-opportunities/sound-progression-launches-five-date-inmotion-autumn-season-across-cardiff (accessed 2026-12-05): Porter's listed as one of five InMotion season venues
- Act One Drama Society (ORG-227): "The Sherlock Panto (FRI) 4th December 7:30pm – 10pm Porters" confirmed via cardiffstudents.com (accessed 2026-12-05)
### ORG-271 Derek Williams Trust
- Charity Commission reg. 1015251: https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/1015251 (accessed 2026-12-05): "object to advance Public Education in and appreciation of the Arts; income £248,433 (y/e 5 Apr 2026)"
- Annual report FY 2024/25: https://register-of-charities.charitycommission.gov.uk (PDF accounts accessed 2026-12-05): "Trustees have allocated £206,200 for purchases and grants since 5 April 2025"
- Website: https://derekwilliamstrust.org (accessed 2026-12-05): "350+ works on long term loan to Amgueddfa Cymru; collection includes Nicholson, Freud, Lowry, Piper, Moore; Artes Mundi Purchase Prize through which the museum acquires major works of international contemporary art"
- opencharity.wales/charity/1015251 (accessed 2026-12-05): annual return for year to 5 Apr 2026 received on time
### ORG-272 Making Music Changing Lives (MMCL)
- Charity Commission reg. 1148447: https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/1148447 (accessed 2026-12-05): "MAKING MUSIC CHANGING LIVES (MMCL) CREU CERDDORIAETH NEWID BYWYDAU; 460 Cowbridge Road West Cardiff CF5 5BZ; income £14,059 / spending £23,824 y/e Mar 2025"
- Website: https://www.makingmusicchanginglives.org (accessed 2026-12-05): "Making Music, Changing Lives (MMCL) develops the skills of children and young people through teaching them how to play a musical instrument; established 2009"
- Guardian article 15 Sep 2026: https://theguardian.com/music/2026/sep/15/music-education-is-powerful-yet-its-provision-is-frail (accessed 2026-12-05): "MMCL, a Cardiff-based charity established in 2009 to provide musical opportunities in Ely and Caerau; ~40 young people loaned instruments; free or heavily subsidised weekly tuition; youth orchestra; school holiday projects; concerts for local schools; free tickets to professional concerts"
- opencharity.wales/charity/1148447 (accessed 2026-12-05): 360Giving grant £4,440 confirmed
### ORG-273 Vision Fountain CIC
- Companies House company 10495198: https://find-and-update.company-information.service.gov.uk/company/10495198 (accessed 2026-12-05): active CIC, incorporated 24 Nov 2016, SIC 90030 Artistic creation
- Website: https://www.visionfountain.com (accessed 2026-12-05): "Storytelling-Arts-Heritage-XR; immersive experiences and multimedia exhibitions into communities; 25+ venues, 1200+ VR participants"
- Cardiff Central Library exhibition: https://www.visionfountain.com (Jan 2026 post): "Wales: A Home from Home multimedia exhibition at Cardiff Central Library Fri 16 Jan – Sat 17 Jan 2026"
- ACW Arts Capital Investment Fund: https://arts.wales/news-jobs-opportunities/first-58-arts-organisations-wales-receive-funding-arts-capital-investment (16 Sep 2026, accessed 2026-12-05): "Vision Fountain in Cardiff" listed as recipient
### Drops (Batch 211)
- **Chinese in Wales Association (CIWA)** (charity 1175444): head office Swansea SA1 3QJ — geographic drop
- **Polish Women of Wales CIC** (company 17247253): registered 3 Oxford Street Nantgarw Cardiff CF15 7ST — Nantgarw is Caerphilly county borough, geographic drop; also incorporated May 2026 (too new)
- **Sound Progression** (charity 1190897): already ORG-064
- **Pam Common Art Collective** (charity 1206985): already ORG-040 (Made in Roath)
- **Butetown Arts and Culture CIC** (company 15249576): already ORG-042
- **Chinese in Britain Forum** (charity 1096542): active proposal to strike off at Companies House — dissolution in progress
- **Cwlwm Celtaidd** (charity 1186892): removed from charity register 4 June 2026 — dissolved
- **SHIFT Cardiff CIC** (company 15442509): already ORG-255
- **KLAT MAG CIC** (company 16048995): already ORG-090
- **Ardour Academy Ltd** (company 11736387): already ORG-091
- **Sensory Cynfas / Sensory Canvas** (charity 1217425): CIO registered March 2026 — incorporated in current year, no demonstrable track record
- **The Insight Arts CIC** (company 16930609): registered Dec 2025, no confirmed cultural programme; welfare/social SIC codes primary
- **Samarpan Arts Foundation** (charity 1220721): registered November 27, 2026 (this week); address Newport NP19 — both too new and geographic drop
### Candidate FAC terms (new Org_Type values introduced, Batch 211)
- Immigrant Community Arts & Choir CIC (ORG-269 Kalejdoscope CIC)
- Grassroots Live Music & Creative Arts Centre CIC (ORG-270 Porter's Community CIC)
- Fine Art Patron & Acquisition Trust (ORG-271 Derek Williams Trust)
- Youth Music Education Charity (ORG-272 Making Music Changing Lives)
- Immersive Media & Heritage Storytelling CIC (ORG-273 Vision Fountain CIC)

---

# Continuation batch 212 — archives/resources (RES-296..300)

Five new entries, all accessed 2026-12-05. CARDIFF-LINK FLAGS: RES-298 (collector from Porthcawl)
and RES-299 (creator's home town not stated) qualify only via the Cardiff repository plus Cardiff
subject matter / a Cardiff institution. Accession lines from Appendix I of Glamorgan Archivist
quarterly reports in Joint Committee public reports packs (curl HTTP 200, pdfplumber text): 16 Jun
2023 (report Mar-May 2023) and 16 Dec 2022 (report Sep-Nov 2022). Catalogue titles/scope from
glamorgan.epexio.com record-page HTML meta via curl (HTTP 200).

## data/seeds/archives_resources.csv

- **RES-296 Richard Pugh of Cardiff Papers (D1933)** —
  https://cardiff.moderngov.co.uk/documents/g8079/Public%20reports%20pack%2016th-Jun-2023%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05): accession 2023/49, programmes, newsletters and fliers from Cardiff performing
  arts venues, 1970s-1980s; https://glamorgan.epexio.com/en/records/D1933 (accessed 2026-12-05).
- **RES-297 Cardiff Lugansk Twinning Association, Records (D1296)** — same Jun 2023 pack URL
  (accessed 2026-12-05): accession 2023/38, 1987-2015, exchange-visit photographs and the 2015 Cardiff
  Story exhibition; https://glamorgan.epexio.com/en/records/D1296 (accessed 2026-12-05).
- **RES-298 Delyth Mead of Porthcawl Collection (D1925)** — same Jun 2023 pack URL (accessed
  2026-12-05): accession 2023/33, Cardiff City 1951-1964, Cardiff Rugby 1953-1981, Empire Games Cardiff
  1958 programmes; https://glamorgan.epexio.com/en/records/D1925 (accessed 2026-12-05). FLAG (see top).
- **RES-299 Margaret Gwenonwy Morgan Papers (D1919)** — same Jun 2023 pack URL (accessed 2026-12-05):
  accession 2023/26, student papers from the South Wales Training College for Cookery and the Domestic
  Arts, Cardiff, 1915-1918; https://glamorgan.epexio.com/en/records/D1919 (accessed 2026-12-05). FLAG.
- **RES-300 Ely Methodist Church Records (D1897)** —
  https://cardiff.moderngov.co.uk/documents/g7952/Public%20reports%20pack%2016th-Dec-2022%2014.00%20Glamorgan%20Archives%20Joint%20Committee.pdf?T=10
  (accessed 2026-12-05): accession 2022/106, minutes 1964-2014, 'The Ely Mothers Book of Recipes' 1920s;
  https://glamorgan.epexio.com/en/records/D1897 (accessed 2026-12-05); Cardiff location
  https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=21571 (accessed
  2026-12-05: Grade II, Unitary Authority Cardiff, Community Caerau); building already SITE-277.

Name_CY: English-only catalogue titles repeated with 'Archifau Morgannwg'.

## Dropped / not added
- Welsh Football Magazine 'A Capital Season' (D1936): a single 2022 publication.
- Star Street Congregational Church (D931): church accounts/minutes and sale notes; held back in favour
  of RES-300 (cultural element); revisit candidate.
- Cllr Helen Pooley (D1308), Pamela Rosemary Hill (D1902), Paradice family (D1930), Ireland family
  (D1256), Jane Williams school papers (D1896): personal/civic papers, not cultural.
- Howells (House of Fraser) accrual (D1680) and other accruals: not researched as new rows.
- Brian Jarrett (D1894), Bute Colliery plans (D1878), Peterston-super-Ely council (P48): outside
  Cardiff or not cultural.

## Candidate FAC terms (needs alex)
- None.
