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
