# German edition: keyword and meta map

For translators and the editor. Read `.claude/de-style-guide.md` first; it wins on terms, voice and typography.

Method (24 Dec 2026): web search with German queries, Google Suggest (hl=de, gl=es), titles of ranking pages. **Search volumes: not measured.** Queries are wording to aim for, not proven demand.

## Glossary conflicts

No query forces a change to the glossary. Three points to keep in mind:

- Searchers type `autonomo` without accent ("autonomo spanien kosten"). Keep "Autónomo" as the glossary says; no unaccented copies.
- Suggest shows "nicht residente" ("steuern in spanien für nicht residente"), the glossary says "Nichtresident". Keep the glossary; it is not a query any page targets.
- People search "Wahl / Wahlen in Spanien", not "Parlamentswahl". Titles and H1 use "Wahl"; body text keeps "Parlamentswahl" (glossary) after first use.

## Rules for all pages

- Titles, descriptions and H1 below are final copy. `{…}` are build values.
- "| Spanified" / "| Spanien am Morgen" appears only where shown (title then stays within 60). No template may append another suffix.
- A year appears only on pages whose figures or event belong to it: calculator H1 (`{calc_year}`, added by the template), hub net salary title, autónomo article, election.
- Keep "Spanien" in every title, H1 or first sentence. Never address one country only (no "für Deutsche" in titles, although Suggest shows "als Deutscher" often): the readers are from DE, AT and CH.
- Answer first: the first paragraph under H1 answers the primary query in 2-3 sentences.
- Give the Spanish term once, in brackets, as the glossary says (ITP, autónomo, PVPC): people search the Spanish word too.
- Each /de/ page: self canonical, `lang="de"`, reciprocal hreflang with every indexable language twin + `x-default` (English). `/de/archive/` and `/de/category/` are noindex and not covered.
- No mention of or links to English videos or the podcast.

## Home and calculator hubs

| URL | Primary; secondary; intent | Title | Meta description | H1 |
|---|---|---|---|---|
| `/de/` | **spanien news deutsch**; spanien nachrichten aktuell; nachrichten spanien auf deutsch; news aus spanien. Daily news, partly navigational | Spanien News auf Deutsch: Spanien am Morgen \| Spanified | Spanien-News auf Deutsch, jeden Morgen: das Wichtigste zu Miete, Steuern, Visa und Arbeit. Online lesen oder kostenlos per E-Mail. | Spanien Nachrichten auf Deutsch, jeden Morgen |
| `/de/calculators/net-salary` | **brutto netto rechner spanien**; gehalt spanien brutto netto; nettogehalt spanien berechnen; gehaltsrechner spanien. Tool | Brutto-Netto-Rechner Spanien {calc_year}: Gehaltsrechner | Dein Nettogehalt in Spanien: Sozialversicherung und IRPF, Erstattung in der Renta, alle Regionen, 12 oder 14 Gehälter, Familie und Beckham-Gesetz. | Brutto-Netto-Rechner Spanien {calc_year} |
| `/de/calculators/autonomo-tax` | **autonomo spanien steuern**; autonomo spanien kosten; steuerrechner spanien autonomo; selbstständig in spanien steuern. Tool | Autónomo-Rechner Spanien: Steuern für Selbstständige | Was zahlst du als Selbstständiger in Spanien? Autónomo-Beitrag und IRPF nach Region, Gewinn und Familie berechnen. Kostenlos. | Steuerrechner für Autónomos in Spanien {calc_year} |
| `/de/calculators/property-buying-cost` | **kaufnebenkosten spanien**; nebenkosten immobilienkauf spanien; grunderwerbsteuer spanien; nebenkosten hauskauf spanien. Tool | Kaufnebenkosten Spanien: Rechner für ITP, IVA und AJD | Kaufnebenkosten in Spanien berechnen: Grunderwerbsteuer (ITP), IVA oder IGIC, AJD, Notar und Grundbuch für jede Region. Kostenlos. | Rechner für Kaufnebenkosten in Spanien {calc_year} |
| `/de/calculators/rental-yield` | **mietrendite spanien**; wohnung in spanien kaufen und vermieten; mietrendite berechnen; vermieten in spanien steuern. Tool, investment check | Mietrendite-Rechner Spanien: brutto, netto, Cashflow | Lohnt sich Vermieten in Spanien? Brutto- und Nettomietrendite, Cashflow und IRR nach IBI, ITP, Hypothek und Steuern, auch für Nichtresidenten. | Mietrendite-Rechner für Spanien {calc_year} |
| `/de/calculators/electricity-bill` | **stromkosten spanien**; strompreis spanien; stromanbieter spanien vergleich; stromrechnung spanien. Tool, comparison | Stromrechner Spanien: Stromrechnung und Tarife prüfen | Stromkosten in Spanien schätzen: Leistung, kWh, Steuern und IVA. Vergleiche Naturgy, Octopus und Iberdrola, PVPC und freien Markt. | Stromrechner für Spanien {calc_year} |

## Amount pages (patterns)

Set in `lang_de.py`. Each description carries figures computed for that amount, so pages are not near-duplicates. Keep the same data blocks as English. No "| Spanified" suffix and no year in titles (year stays in H1 and answer). Money as `30.000 €` with a no-break space. Check the longest rendered amount: title ≤60, description ≤155.

| Page type; query; intent | Title | H1 | Meta description |
|---|---|---|---|
| Salary, annual; «{amount} brutto netto spanien». How much is left | {amount} Jahresbrutto in Spanien: {net} netto im Monat | {amount} brutto im Jahr in Spanien: {net} netto im Monat ({calc_year}) | {amount} brutto im Jahr: rund {net} netto im Monat bei 12 Gehältern, {payslip14} bei 14 plus Extragehälter. Madrid, ohne Kinder, alle Regionen. |
| Salary, monthly; «{amount} brutto in netto spanien» (seen verbatim in Suggest). How much is left | {amount} brutto in netto: {net} im Monat in Spanien | {amount} brutto in netto in Spanien: {net} im Monat ({calc_year}) | {amount} brutto im Monat ({gross} im Jahr) sind in Spanien rund {net} netto nach Sozialversicherung und IRPF. Madrid, alle Regionen im Vergleich. |
| Autónomo, annual profit; «autonomo spanien {amount} netto steuern». What is left | {amount} Gewinn als Autónomo: {net} netto im Monat | {amount} Gewinn als Autónomo in Spanien: {net} netto im Monat ({calc_year}) | Von {amount} Gewinn im Jahr bleiben Autónomos in Spanien rund {net} im Monat, nach Beitrag und IRPF. Beispiel Madrid, auch mit Tarifa plana. |
| Autónomo, monthly target; «selbstständig in spanien {target} netto». Required profit | {target} netto als Autónomo in Spanien: nötiger Gewinn | Wie viel Gewinn brauchst du als Autónomo für {target} netto? ({calc_year}) | Für {target} netto im Monat brauchst du als Autónomo in Spanien etwa {revenue} Gewinn im Jahr. Mit Beitrag, IRPF und Tarifa plana. |
| Rental yield by price; «wohnung spanien {price} mietrendite». Investment check | Wohnung für {price} in Spanien: Mietrendite und Miete | Mietrendite einer Wohnung für {price} in Spanien ({calc_year}) | Wohnung für {price}, Miete {rent} im Monat: {gross} brutto, rund {netyield} netto in Madrid. Nötige Miete für 4 bis 8 % Rendite. |

`4 bis 8 %` needs a no-break space before `%`.

## Articles

Title = `meta_title`, H1 = `title` in `data/articles_de/<slug>.md`.

| Slug (`/de/articles/…`); primary; secondary; intent | Title | Meta description | H1 |
|---|---|---|---|
| `autonomo-taxes-spain`: **selbstständig in spanien steuern**; autonomo spanien steuern; autónomo spanien anmelden; autonomo spanien kosten. Guide | Autónomo in Spanien 2026: Steuern und Beiträge erklärt | Selbstständig in Spanien: 15 Beitragsstufen, IRPF, IVA, Formulare 130 und 303, Abzüge und Tarifa plana für 2026, mit Rechenbeispiel. | Selbstständig in Spanien: Steuern und Beiträge für Autónomos 2026 |
| `spain-property-guide`: **immobilie in spanien kaufen**; wohnung kaufen spanien was ist zu beachten; haus kaufen in spanien; hauskauf spanien ablauf. Guide | Immobilie in Spanien kaufen: Ablauf, Kosten, Steuern | Wohnung oder Haus in Spanien kaufen: Ablauf, 8–12 % Nebenkosten, NIE, nota simple, Anzahlung, Hypothek, ITP oder IVA und laufende Kosten. | Immobilie in Spanien kaufen, halten und verkaufen: der komplette Ratgeber |
| `spain-housing-crisis`: **wohnungsnot spanien**; wohnungskrise spanien; warum sind die mieten in spanien so hoch; mietpreise spanien. Explainer | Wohnungsnot in Spanien: Ursachen und Lösungen \| Spanified | Warum die Mieten in Spanien steigen: 750.000 fehlende Wohnungen, wenig Sozialwohnungen, zu wenig Neubau. Was Auckland, Austin und Wien taten. | Wohnungskrise in Spanien: die Ursachen und was anderswo geholfen hat |
| `spain-election-2026-promises`: **wahl spanien 2026**; wahlen in spanien 2026 ergebnisse; wahlprogramm PP Vox; regierung spanien. News explainer | Wahl Spanien 2026: Was die Parteien versprechen | PP und Vox haben die Mehrheit. 865 Versprechen von 12 Parteien im Check: was bei Wohnen, Steuern und Einwanderung realistisch ist, mit Quellen. | Wahl in Spanien 2026: Was die Parteien versprechen und was davon realistisch ist |
| `how-spain-is-governed`: **politisches system spanien**; staatsform spanien; regierung spanien; politisches system spanien schaubild. Explainer | Politisches System Spanien: König, Cortes, Regierung | Spaniens politisches System mit Schaubildern: König, Kongress und Senat, Gesetze und Dekrete, Wahl des Ministerpräsidenten, Gerichte, Regionen. | Politisches System Spaniens: König, Parlament und Ministerpräsident |
| `how-spain-votes`: **wahlsystem spanien**; d’hondt verfahren spanien; senat spanien wahl; wahlen in spanien. Explainer | Wahlsystem Spanien: d’Hondt, Wahlkreise und Senat | So wählt Spanien: zwei Stimmzettel, 52 Wahlkreise, geschlossene Listen, d’Hondt Schritt für Schritt, der Senat und wer wählen darf. | Wahlsystem in Spanien: So funktionieren d’Hondt und Senatswahl |
| `switching-electricity-provider-spain`: **stromanbieter wechseln spanien**; stromanbieter spanien; stromrechnung spanien; günstiger stromanbieter spanien. How-to, first person | Stromanbieter in Spanien wechseln: so geht’s \| Spanified | Stromanbieter in Spanien wechseln, selbst ausprobiert: was am Telefon passiert, wie die Rechnung aufgebaut ist und der kostenlose CNMC-Vergleich. | Stromanbieter in Spanien wechseln und dabei wirklich sparen |

### H2/FAQ to phrase as questions

Change only these; other headings translate normally. FAQ questions must match the visible text and the FAQ JSON-LD exactly. Add no facts.

| Article | Headings / FAQ wording |
|---|---|
| autonomo | H2: «Wer gilt in Spanien als Autónomo?»; «Wie hoch ist der Autónomo-Beitrag?»; «Was kannst du als Autónomo absetzen?». FAQ: «Wie viel Steuern zahlt man als Selbstständiger in Spanien?», «Wie hoch ist der Autónomo-Beitrag 2026?», «Brauchst du als Autónomo eine Gestoría?», «Zahlen digitale Nomaden mit Visum Autónomo-Steuern?» |
| property | H2: «Wie viel Geld brauchst du wirklich?»; «Wie läuft der Immobilienkauf in Spanien ab?»; «Ist der Preis fair?»; «Welche Unterlagen solltest du vor dem Kauf prüfen?»; «Was kostet eine Immobilie in Spanien im Unterhalt?». FAQ: «Können Ausländer in Spanien eine Immobilie kaufen?», «Wie hoch sind die Kaufnebenkosten in Spanien?», «Welche Steuern zahlst du jährlich als Eigentümer in Spanien?» |
| housing | H2: «Warum sind die Mieten in Spanien so hoch?» (for "Why it happened"); «Wie viele Wohnungen fehlen in Spanien?»; «Warum hat Spanien so wenig Sozialwohnungen?». FAQ: «Warum ist Wohnen in Spanien so teuer?», «Sind Ferienwohnungen schuld an den hohen Mieten?», «Wann sinken die Mieten in Spanien?» |
| election | H2: «Wer hat die Wahl in Spanien gewonnen?» (result section, keep "PP und Vox haben die Mehrheit" as its first sentence); «Was bedeutet das für dich?». FAQ: «Dürfen Ausländer in Spanien wählen?», «Welche Parteien wollen das Beckham-Gesetz abschaffen?» |
| governed | H2: «Was darf der König?»; «Wie wird der Ministerpräsident gewählt?»; «Wie entsteht ein Gesetz?». FAQ: «Wählen die Spanier den Ministerpräsidenten direkt?», «Was macht der König von Spanien?», «Was ist der Unterschied zwischen Kongress und Senat?» |
| votes | H2: «Wie funktioniert das d’Hondt-Verfahren?»; «Wie wird der Senat gewählt?»; «Dürfen Ausländer in Spanien wählen?». FAQ: «Wie viele Sitze hat der spanische Kongress?» |
| electricity | H2: «Wie ist eine spanische Stromrechnung aufgebaut?». FAQ: «Gibt es eine Strafe für den Wechsel des Stromanbieters in Spanien?», «Brauchst du perfektes Spanisch für den Wechsel?», «Welcher Tarif ist wirklich günstiger?» |

## Quizzes

The quiz template builds the title from the quiz `title`, so title = H1. In `lang_de.py` map `"{title} — Spanified"` to `"{title}"`.

| URL; primary; secondary; intent | Title and H1 (`title` in `data/quizzes/de/<slug>.json`) | Meta description (`meta_description`) |
|---|---|---|
| `/de/quiz/ai-or-real`: **spanien quiz**; spanien quiz lustig; spanien quiz fragen; fake news quiz. Play, share | Echt oder KI? Erkennst du die erfundene Spanien-News? | Zehn Meldungen aus Spanien: Manche sind wirklich passiert, andere hat eine KI erfunden. Erkennst du den Unterschied? Zwei Minuten. |
| `/de/quiz/spanish-law-or-myth`: **kuriose gesetze spanien**; komische gesetze in spanien; gesetze in spanien für touristen; spanien quiz. Play, curiosity | Spanisches Gesetz oder erfunden? Das Spanien-Quiz | Kuriose Gesetze in Spanien: Welche gelten wirklich, welche haben wir erfunden? Zehn Fragen, zwei Minuten. |

The two quizzes aim at different queries; keep «kuriose Gesetze» off the AI quiz. Check the real/fake split before writing "Hälfte": the descriptions above avoid it.

## Other pages

| URL; primary; secondary; intent | Title | Meta description | H1 |
|---|---|---|---|
| `/de/articles/`: **leben in spanien**; auswandern nach spanien; steuern in spanien; spanien ratgeber. Browse guides | Leben in Spanien: Ratgeber zu Steuern, Wohnen, Alltag | Ratgeber zum Leben in Spanien: Strom, Steuern, Selbstständigkeit, Immobilienkauf, Wohnungsmarkt und Wahlen. Konkret und verständlich. | Ratgeber zum Leben in Spanien |
| `/de/subscribe`: **spanien newsletter**; spanien news per e-mail; spanien nachrichten deutsch. Subscribe | Spanien-Newsletter auf Deutsch \| Spanien am Morgen | Kostenloser Spanien-Newsletter auf Deutsch: das Wichtigste in 5 Minuten, eine E-Mail am Tag. Jederzeit abbestellbar. | Abonniere „Spanien am Morgen“ |
| `/de/about`: **spanien am morgen**; spanien nachrichten quellen. Trust | Über Spanien am Morgen \| Spanified | So wird aus spanischen Zeitungen ein Überblick in 5 Minuten: Quellen, Prüfung durch einen Menschen und Regeln für den Einsatz von KI. | Über Spanified |
| `/de/editor`: **Dmytro Shvechikov**. Trust | Dmytro Shvechikov, Gründer und Redakteur \| Spanified | Dmytro Shvechikov betreut „Spanien am Morgen“: Er wählt die Meldungen aus, prüft die KI-Zusammenfassungen und vergleicht sie mit den Originalen. | Dmytro Shvechikov |
| `/de/contact`. Navigational | Kontakt \| Spanified | Schreib uns: Fragen, Korrekturen, Feedback, Hinweise oder Presseanfragen. Wir lesen alles und antworten meist innerhalb weniger Tage. | Schreib uns |
| `/de/privacy`. Legal | Datenschutzerklärung \| Spanified | Datenschutzerklärung von Spanified: welche Daten wir erheben (Newsletter-E-Mail, Statistik mit Einwilligung), warum, und deine Rechte nach DSGVO. | Datenschutzerklärung |
| `/de/cookies`. Legal | Cookie-Richtlinie \| Spanified | Welche Cookies und Browserspeicher Spanified nutzt, welche deine Einwilligung brauchen und wie du deine Auswahl änderst. | Cookie-Richtlinie |
| `/de/terms`. Legal | Nutzungsbedingungen \| Spanified | Nutzungsbedingungen von Spanified: kostenloser Newsletter und Website, KI-gestützte Inhalte, keine Fachberatung, zulässige Nutzung. | Nutzungsbedingungen |

`confirm`, `success`, `unsubscribe` and quiz result/signup pages are noindex: translate, no keyword work.

## Internal links (German to German)

1. `spain-property-guide` <-> `/de/calculators/property-buying-cost` («Kaufnebenkosten berechnen») and `/de/calculators/rental-yield` («Mietrendite berechnen»).
2. `autonomo-taxes-spain` <-> `/de/calculators/autonomo-tax` («Autónomo-Rechner»); calculator -> `net-salary` («mit einem Angestelltengehalt vergleichen»).
3. `spain-housing-crisis` <-> `spain-property-guide` («Immobilie in Spanien kaufen»); crisis -> rental yield calculator.
4. `spain-election-2026-promises` <-> `how-spain-votes` («Wahlsystem in Spanien») <-> `how-spain-is-governed` («politisches System Spaniens»).
5. `switching-electricity-provider-spain` <-> `/de/calculators/electricity-bill` («Stromrechner»).

Every internal link on a /de/ page points to the /de/ twin when it exists. Home links to the five calculator hubs and `/de/articles/`.

## Cannibalisation risks

| Pages | Split |
|---|---|
| property guide vs buying-cost calculator | Guide: «Immobilie kaufen» (process). Calculator: «Kaufnebenkosten … Rechner». The guide's cost section links to the calculator; "Rechner" never in the guide title or H1. |
| autónomo article vs autónomo calculator vs amount pages | Article: «selbstständig in Spanien» (rules). Hub: «Rechner». Amount pages: one figure each. |
| housing crisis vs property guide | Crisis: «Wohnungsnot», «Mieten». Guide: buying. Neither targets the other's words in title or H1. |
| governed vs votes vs election | Governed: «politisches System». Votes: «Wahlsystem». Election: «Wahl 2026». «wahlen in spanien» belongs to the election page first. |
| electricity article vs electricity calculator | Article: «Anbieter wechseln». Calculator: «Stromkosten», «Stromrechner». |
| salary annual vs monthly amount pages | Annual titles say "Jahresbrutto", monthly "brutto in netto … im Monat". |
| rental hub vs price pages | Only the hub uses "Rechner". |
| home vs subscribe | Home: news. Subscribe: newsletter. |
