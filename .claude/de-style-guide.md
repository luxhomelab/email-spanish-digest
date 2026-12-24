# German edition: style guide and glossary

For everyone who writes or edits German copy for spanified.com/de/. English is
the source of truth for facts; the Spanish twin is the reference for official
Spanish terms. The Russian twin shows how a translated language is wired, not
how to phrase anything.

## Reader and voice

- Reader: a German-speaking adult (Germany, Austria, Switzerland) who lives in
  Spain, plans to move, or owns or wants to buy a home there. Never assume one
  of the three countries or its rules.
- Address: **«du»**, lower case (du, dir, dein). Friendly, plain, concrete,
  never chummy. Legal pages (privacy, cookies, terms) use «du» too.
- Translate meaning, not words. If a German speaker would not say it, rewrite
  it. Short sentences, verbs instead of -ung chains, no nested clauses.
- No officialese, no advertising clichés, no "nicht nur …, sondern auch" as a
  tic, no staged questions, no exclamation marks unless the source needs one.
  Avoid calques: "macht Sinn", "am Ende des Tages", "in 2026" (write "2026" or
  "im Jahr 2026"), "einmal mehr", "realisieren" for "to notice".
- Gender: neutral wording where it reads naturally (Beschäftigte,
  Selbstständige, Mietende only if it does not sound forced), otherwise the
  usual plural (Mieter, Käufer). No asterisk, colon or inner capital I.
- Jokes and wordplay (quizzes above all): find a German joke that works, do not
  translate the English one word for word.
- Politics: neutral wording, exactly as strong as the source. Add nothing.
  Reported claims stay reported ("laut …", Konjunktiv I where it is natural).

### Where the author speaks himself

Pages: editor, about, the editor block on subscribe, confirm/success notes, and
every article passage in the first person. Dmytro is a software engineer who
lives in Spain; he writes the way he would tell it to a friend over coffee:

- first person, short sentences, everyday words, contractions people really say
  ("gibt's", "hab ich") at most now and then;
- a sentence may start with "Und", "Aber", "Also"; particles (ja, halt, eben,
  mal) in small doses;
- no slogans, no summaries at the end of a paragraph, no perfect triads;
- invent no biography, feelings or anecdotes that the source does not have.

His name stays in Latin letters: **Dmytro Shvechikov**.

## Never change

Numbers, dates, rates, thresholds, law references, names of sources, URLs, HTML
tags, classes, ids, attributes, `{placeholders}`, Jinja code, `:::` directives,
slugs, frontmatter keys, JSON keys. Do not add facts. If the source looks
wrong, translate it as is and report it.

## Name of the edition

- Spain Daily (the newsletter/edition) = **«Spanien am Morgen»**. In running
  text with German quotes: „Spanien am Morgen“; in titles and after a pipe
  without quotes: `… | Spanien am Morgen`. It is not declined and takes no
  article.
- Spanified stays Spanified.
- digest / edition = Ausgabe. archive = Archiv. newsletter = Newsletter (der).
- subscribe = abonnieren / anmelden; unsubscribe = abbestellen / abmelden.

## No English media, no social accounts, no audience claims

- The videos and the podcast are in English. German pages have no video embeds,
  no podcast player, no links to YouTube or podcast platforms, and no sentences
  that mention them ("im Video unten"). Drop the `::: video …` directives and
  any such sentence. Links to Spanish or English official sources and press
  stay.
- The German edition has no social accounts yet: no links to Threads, Reddit,
  Facebook, Telegram and no "folge uns". Share buttons and the editor's personal
  LinkedIn stay.
- The German list starts from zero: no subscriber or reader counts, no "so kam
  sie bei unseren Lesern an". No testimonials.
- The newsletter goes out every day around 08:00 Madrid time; that promise
  is fine.

## Typography

- Quotes „…“ (U+201E, U+201C), nested ‚…‘. Never straight quotes in visible
  text. In JSON a straight " inside a string breaks the file.
- Dash: en dash with spaces ( – ), sparingly. Ranges: 10–15, no spaces.
- ß and umlauts as in Germany (not ss, not ae).
- Money: `300.000 €`, `5.101,20 €`, `1,5 Mio. €`. Thousands dot from 1.000 up;
  decimal comma; no-break space (U+00A0) before €, % and units.
- Percent: `10 %`, `6,5 %` with a no-break space.
- Dates: 22. Dezember 2026; short: 22. Dez. 2026. Time: 08:00 Uhr.
- Plurals: 1 Meldung, 2 Meldungen.
- Headings: normal German capitalisation, no full stop. Compounds: join them,
  or use a hyphen when they get longer than about 20 letters
  (Grunderwerbsteuer-Rechner). They must fit a 320 px screen.
- In news stories (`data/digests_de`) amounts are written with the word Euro:
  "1.163 Euro", "2,3 Millionen Euro", and percent as "10 Prozent".

## Spanish terms

Rule: German meaning first, the Spanish term in brackets the first time on the
page, because the reader will meet it in documents: "Grunderwerbsteuer (ITP)".
After that use the short form readers really use. Spanish nouns keep their lower
case in brackets; as German words they are capitalised (der Autónomo). Do not
equate a Spanish body or tax with a German one as if they were the same.
Abbreviations stay: ITP, IVA, IRPF, AJD, IGIC, IPSI, NIE, TIE, IBI, SMI, PVPC,
IPC, BOE, AEAT.

| Spanish / English | German |
|---|---|
| autónomo, self-employed | Selbstständige (autónomos), then Autónomo / Autónomos |
| cuota de autónomos | Autónomo-Beitrag (cuota) |
| tarifa plana | ermäßigter Beitrag (tarifa plana), then Tarifa plana |
| Seguridad Social, Social Security | Sozialversicherung (Seguridad Social) |
| IRPF, income tax | Einkommensteuer (IRPF), then IRPF |
| retención, withholding | IRPF-Einbehalt |
| Renta, declaración de la renta | Einkommensteuererklärung (Renta), then Renta or Steuererklärung |
| IVA, VAT | Mehrwertsteuer (IVA), then IVA |
| Hacienda, AEAT, Tax Agency | Finanzamt (Agencia Tributaria), then Finanzamt |
| gross / net salary | Bruttogehalt / Nettogehalt |
| nómina, payslip | Gehaltsabrechnung (nómina), then Gehaltsabrechnung |
| 12 / 14 pagas | 12 / 14 Gehälter im Jahr |
| pagas extra | Extragehälter (pagas extra) |
| Beckham law | Beckham-Gesetz |
| SMI, minimum wage | Mindestlohn (SMI) |
| comunidad autónoma, region | autonome Gemeinschaft at first mention, then Region |
| resale / new build | Bestandsimmobilie / Neubau |
| transfer tax ITP | Grunderwerbsteuer (ITP), then ITP |
| stamp duty AJD | Stempelsteuer (AJD), then AJD |
| arras | Anzahlung (arras), then Anzahlung |
| escritura | notarieller Kaufvertrag (escritura) |
| notary / registry | Notar / Grundbuch (Registro de la Propiedad) |
| IBI | Grundsteuer (IBI) |
| gestoría | Gestoría (Büro für Behörden- und Steuersachen) |
| mortgage | Hypothek (not "Hypothekendarlehen"), Immobilienkredit where natural |
| non-resident | Nichtresident |
| resident | Resident |
| rental yield gross / net | Bruttomietrendite / Nettomietrendite |
| cash flow, IRR | Cashflow, interner Zinsfuß (IRR) |
| landlord / tenant | Vermieter / Mieter |
| holiday let, tourist rental | Ferienvermietung, Ferienwohnung |
| stressed area, zona tensionada | angespannter Wohnungsmarkt (zona tensionada) |
| rent cap | Mietendeckel (articles, calculators); the maximum itself: Obergrenze |
| okupas | Hausbesetzer (okupas) |
| community fee, comunidad | Hausgeld (comunidad) |
| electricity bill | Stromrechnung |
| potencia contratada | vertraglich vereinbarte Leistung (potencia contratada), then Leistung |
| free market / regulated tariff | freier Markt / regulierter Tarif (PVPC) |
| residence permit, TIE | Aufenthaltserlaubnis, TIE-Karte |
| nationality, citizenship | Staatsangehörigkeit |
| digital nomad visa | Visum für digitale Nomaden |
| Congress / Senate / Cortes | Kongress / Senat / Cortes (Parlament) |
| prime minister (Spain) | Ministerpräsident |
| general election | Parlamentswahl |
| decree-law | Königliches Gesetzesdekret, then Dekret |
| Supreme / Constitutional Court | Oberster Gerichtshof / Verfassungsgericht |
| National Court (Audiencia Nacional) | Nationaler Gerichtshof |
| Guardia Civil, Policía Nacional | Guardia Civil, Nationalpolizei |
| right-wing / far-right | as strong as the source: konservativ, rechts, rechtsextrem only if it says far right / extreme right |
| PP, PSOE, Vox, Sumar, Podemos, Junts, ERC, PNV, Bildu, BNG | unchanged |

People: Spanish spelling with accents (Pedro Sánchez, Alberto Núñez Feijóo).

Places: Madrid, Barcelona, Katalonien, Andalusien, Region Valencia, Alicante,
Baskenland, Navarra, Galicien, Asturien, Kantabrien, La Rioja, Aragonien,
Kastilien und León, Kastilien-La Mancha, Extremadura, Murcia, Balearen,
Kanarische Inseln (Kanaren), Ceuta, Melilla, Sevilla, Saragossa, Málaga, Bilbao,
San Sebastián, Palma, Las Palmas, Teneriffa, Mallorca, Gran Canaria, Gijón,
A Coruña, Girona, Lleida, Córdoba.

Companies, media and brands stay as they are: Mercadona, Idealista, Renfe,
Iberdrola, El País.

## Calculator terms

One word per thing in all calculators, amount pages and JS strings. The short
form is for labels, table heads and buttons.

| English | German | Short / note |
|---|---|---|
| net revenue (autónomo: income after business expenses) | Gewinn; at first mention "Gewinn, also Einnahmen minus Betriebsausgaben" | never "Nettoumsatz" |
| take-home, net pay | netto; was netto bleibt | Netto |
| gross salary | Bruttogehalt | Brutto |
| payslips a year | Gehälter im Jahr: 12 oder 14 | |
| Social Security (what you pay) | Sozialversicherungsbeiträge | Sozialabgaben |
| autónomo quota | Autónomo-Beitrag; regulärer / ermäßigter Beitrag | Beitrag |
| MEI levy | MEI-Zuschlag | |
| bracket (SS and IRPF) | Stufe | |
| state / regional part, half | staatlicher / regionaler Teil | Staat / Region |
| effective / marginal rate | effektiver Steuersatz / Grenzsteuersatz | |
| taxable base | Bemessungsgrundlage | |
| personal minimum | persönlicher Freibetrag (mínimo personal) | Freibetrag |
| payslip withholding | IRPF-Einbehalt vom Gehalt | |
| Renta refund / payment | Erstattung / Nachzahlung | |
| cash-on-cash | Eigenkapitalrendite (Cash-on-Cash) | Cash-on-Cash |
| vacancy | Leerstand | |
| closing costs / purchase tax | Kaufnebenkosten / Steuer beim Kauf | |
| cash needed up front | nötiges Eigenkapital | |
| equity | Eigenkapital in der Immobilie (Wert minus Restschuld) | |
| rental reduction (art. 23.2) | Abzug für Vermietung | |
| contracted power / power term | vereinbarte Leistung / Leistungspreis | Leistung |
| flat / time-of-use tariff | Einheitstarif / Tarif nach Uhrzeit | |
| punta / llano / valle | Hochtarif / Mitteltarif / Niedertarif | valle includes weekends, so not "Nachttarif" |
| electricity tax | Stromsteuer | |
| individual autónomo / company director | normaler Autónomo / Autónomo mit eigener Firma | |

## Files

| What | Source | German |
|---|---|---|
| Digests | `data/digests/<date>.json` | `data/digests_de/<date>.json` |
| Articles | `data/articles/<slug>.md` | `data/articles_de/<slug>.md` |
| Article graphics | `templates/partials/article-graphics/<slug>/<name>.html` | `…/<slug>/de/<name>.html` |
| Quizzes | `data/quizzes/es/<slug>.json` (overlay shape) | `data/quizzes/de/<slug>.json` |
| Election data | `data/election-2026/es/` (overlay shape) | `data/election-2026/de/` |
| Static pages | `templates/<name>`, `templates/ru/<name>` | `templates/de/<name>` |
| UI strings, amount pages | `lang_ru.py` | `lang_de.py` |
| Calculator page copy | inline in `templates/calculator-*.html` | `templates/calc-copy/de/*.html` |
| Calculator JS strings | `static/js/<calc>-ru.js` | `static/js/<calc>-de.js` |
