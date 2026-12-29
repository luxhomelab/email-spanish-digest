# French edition: style guide and glossary

For everyone who writes or edits French copy for spanified.com/fr/. English is
the source of truth for facts; the Spanish twin is the reference for official
Spanish terms. The German twin shows how a translated language is wired (files,
markup, what is left out), not how to phrase anything.

## Reader and voice

- Reader: a French-speaking adult (France, Belgium, Switzerland, Québec, North
  Africa) who lives in Spain, plans to move, or owns or wants to buy a home
  there. Never assume one country or its rules.
- Address: **«vous»** everywhere, quizzes and the author's own texts included.
  Friendly, plain, concrete. Never "tu", never "on" as a disguised "tu".
- Translate meaning, not words. If a French speaker would not say it, rewrite
  it. Short sentences, verbs instead of noun chains ("quand vous achetez", not
  "lors de l’acquisition"), active voice.
- No officialese ("il convient de", "afin de", "dans le cadre de", "procéder
  à"), no advertising clichés, no "non seulement … mais aussi" as a tic, no
  "que vous soyez … ou …", no staged questions, no exclamation marks unless the
  source needs one.
- Avoid calques: "faire sens", "à la fin de la journée", "adresser un problème",
  "supporter" for "prendre en charge", "opportunité" for "occasion", "digital"
  for "numérique" (but: visa nomade digital, the usual name), "basé sur" as a
  reflex, "définitivement" for "definitely", "éventuellement" for "eventually".
- Do not chain present participles ("permettant", "offrant"). Do not start
  sentence after sentence with "Cela" or "Il s’agit de".
- Gender: neutral wording where it reads naturally (les salariés, les
  locataires, les indépendants). No middle dot, no "(e)".
- Jokes and wordplay (quizzes above all): find a French joke that works, do not
  translate the English one word for word.
- Politics: neutral wording, exactly as strong as the source. Add nothing.
  Reported claims stay reported ("selon …", conditional where natural).

### Where the author speaks himself

Pages: editor, about, the editor block on subscribe, confirm/success notes, and
every article passage in the first person. Dmytro is a software engineer who
lives in Spain; he writes the way he would tell it to an acquaintance over
coffee, still with «vous»:

- first person, short sentences, everyday words ("ça", "du coup", "bref", "en
  fait" now and then, never all of them on one page);
- a sentence may start with "Et", "Mais", "Alors"; keep "ne" in negations;
- "on" for "we/people in general" is fine here;
- no slogans, no summary at the end of a paragraph, no perfect triads;
- invent no biography, feelings or anecdotes that the source does not have;
- avoid agreement that states the author's gender where an easy rewording
  exists, unless the source or the Spanish twin already states it.

His name stays in Latin letters: **Dmytro Shvechikov**.

## Never change

Numbers, dates, rates, thresholds, law references, names of sources, URLs, HTML
tags, classes, ids, attributes, `{placeholders}`, Jinja code, `:::` directives,
slugs, frontmatter keys, JSON keys. Do not add facts. If the source looks
wrong, translate it as is and report it.

## Name of the edition

- Spain Daily (the newsletter/edition) = **L’Espagne au quotidien**. In running
  text in guillemets: « L’Espagne au quotidien »; in titles and after a pipe
  without: `… | L’Espagne au quotidien`. The article stays: "la newsletter
  « L’Espagne au quotidien »", "recevoir « L’Espagne au quotidien »". Avoid "de
  L’Espagne au quotidien" by putting "la newsletter" or "l’édition" in front.
- Spanified stays Spanified.
- digest / edition = édition (f.). archive = archives (f. pl.). newsletter =
  newsletter (f.). story / news item = actualité, info.
- subscribe = s’abonner, s’inscrire; unsubscribe = se désinscrire.

## No English media, no social accounts, no audience claims

- The videos and the podcast are in English. French pages have no video embeds,
  no podcast player, no links to YouTube or podcast platforms, and no sentences
  that mention them ("dans la vidéo ci-dessous"). Drop the `::: video …`
  directives and any such sentence. Links to Spanish or English official
  sources and press stay.
- The French edition has **no social accounts yet**. Never link another
  language's accounts and do not write "suivez-nous". A social block copied from
  another language stays inside `{% if socials() %}`.
- The French list starts from zero: no subscriber or reader counts, no "voici ce
  qu’ont reçu nos lecteurs". No testimonials.
- The newsletter goes out every day around 08:00 Madrid time; that promise is
  fine.

## Typography

- Apostrophe **’** (U+2019) in all visible text, never '. In `STRINGS` keys and
  code the English straight ones stay.
- Quotes « … » with no-break spaces inside; nested “…”. Never straight quotes in
  visible text. In JSON a straight " inside a string breaks the file.
- No-break space (U+00A0, not U+202F) before : ; ? ! % € and », after «, between
  a number and its unit, and as the thousands separator. In HTML templates the
  character itself or `&nbsp;`; in `.py` and `.js` strings `\u00a0` or the
  character, as the file already does. No space before : in URLs, times, code.
- Dash: en dash with spaces ( – ), sparingly; a comma or a full stop is usually
  better. Never an em dash. Ranges: "de 10 à 15" in prose, 10–15 in tables.
- Money: `300 000 €`, `5 101,20 €`, `1,5 M€` in tables and labels, "1,5 million
  d’euros" in prose. Decimal comma. "million" is singular below 2.
- Percent: `10 %`, `6,5 %`.
- Dates: 22 décembre 2026, 1er mars 2026; short: 22 déc. 2026. Months and days
  in lower case. Time: 8 h, 8 h 30 (heure de Madrid).
- Plurals: 0 or 1 actualité, 2 actualités.
- Headings, titles and buttons: capital only on the first word and proper nouns,
  no full stop. Accents on capitals (État, À propos, Économie). Everything must
  fit a 320 px screen: prefer the short word on labels and buttons.
- Nationalities: les Espagnols, but le gouvernement espagnol, l’espagnol.
- In news stories (`data/digests_fr`) amounts are written with the word euros:
  "1 163 euros", "2,3 millions d’euros"; percent as "10 %".

## Spanish terms

Rule: French meaning first, the Spanish term in brackets the first time on the
page, because the reader will meet it in documents: "droits de mutation (ITP)".
After that use the short form readers really use. Do not equate a Spanish body
or tax with a French one as if they were the same: Hacienda is not "la DGFiP",
an autónomo is not an "auto-entrepreneur" or "micro-entrepreneur".
Abbreviations stay: ITP, IVA, IRPF, AJD, IGIC, IPSI, NIE, TIE, IBI, SMI, PVPC,
BOE, AEAT.

| Spanish / English | French |
|---|---|
| autónomo, self-employed | travailleur indépendant (autónomo), then autónomo / autónomos |
| cuota de autónomos | cotisation d’autónomo (cuota), then cotisation |
| tarifa plana | tarif réduit (tarifa plana), then tarifa plana |
| Seguridad Social, Social Security | Sécurité sociale (Seguridad Social) |
| IRPF, income tax | impôt sur le revenu (IRPF), then IRPF (m.: l’IRPF) |
| modelo 130, form 130 | modelo 130 (formulaire fiscal), then modelo 130 |
| retención, withholding | retenue à la source (IRPF), then retenue |
| Renta, declaración de la renta | déclaration de revenus (Renta), then Renta or déclaration |
| IVA, VAT | TVA (IVA), then IVA |
| Hacienda, AEAT, Tax Agency | le fisc (Agencia Tributaria), then le fisc |
| gross / net salary | salaire brut / salaire net |
| nómina, payslip | fiche de paie (nómina), then fiche de paie |
| calculator | simulateur (never "calculatrice") |
| 12 / 14 pagas | 12 / 14 versements par an |
| pagas extra | mois supplémentaires (pagas extra), then pagas extra |
| Beckham law | loi Beckham |
| SMI, minimum wage | salaire minimum (SMI) |
| CPI, inflation (IPC) | inflation, prix à la consommation (IPC) |
| comunidad autónoma, region | communauté autonome at first mention, then région |
| resale / new build | logement ancien / logement neuf |
| transfer tax ITP | droits de mutation (ITP), then ITP (m.) |
| stamp duty AJD | droit de timbre (AJD), then AJD |
| purchase costs | frais d’achat (not "frais de notaire": in Spain the notary is a small part) |
| arras | arrhes (contrat d’arras), then arras |
| escritura | acte de vente notarié (escritura) |
| notary / registry | notaire / registre foncier (Registro de la Propiedad) |
| nota simple | nota simple (extrait du registre foncier) |
| IBI | taxe foncière (IBI), then IBI |
| gestoría | gestoría (cabinet qui gère vos démarches) |
| mortgage | prêt immobilier (hipoteca); "hypothèque" only for the security itself |
| non-resident / resident | non-résident / résident |
| rental yield gross / net | rendement locatif brut / net |
| cash flow, IRR | cash-flow, taux de rendement interne (TRI) |
| landlord / tenant | propriétaire (bailleur in legal text) / locataire |
| holiday let, tourist rental | location touristique, location de vacances |
| stressed area, zona tensionada | zone tendue (zona tensionada) |
| rent cap | plafonnement des loyers; the maximum itself: plafond |
| okupas | squatteurs (okupas) |
| community fee, comunidad | charges de copropriété (comunidad) |
| social / public housing | logement social / logement public; VPO: logement protégé (VPO) |
| electricity bill | facture d’électricité |
| potencia contratada | puissance souscrite (potencia contratada), then puissance |
| free market / regulated tariff | marché libre / tarif réglementé (PVPC) |
| residence permit, TIE | titre de séjour, carte TIE |
| nationality, citizenship | nationalité |
| digital nomad visa | visa nomade digital |
| migrant regularisation, arraigo | régularisation, arraigo (enracinement) |
| Congress / Senate / Cortes | Congrès des députés / Sénat / Cortes (Parlement) |
| prime minister (Spain) | président du gouvernement (never "Premier ministre", never "le président" alone) |
| cabinet, Council of Ministers | Conseil des ministres |
| general election | élections générales (never "législatives"/"élection présidentielle") |
| early election | élections anticipées |
| decree-law | décret-loi royal, then décret-loi |
| Supreme / Constitutional Court | Tribunal suprême / Tribunal constitutionnel |
| National Court (Audiencia Nacional) | Audience nationale |
| Guardia Civil, Policía Nacional | Garde civile, Police nationale |
| right-wing / far-right | as strong as the source: conservateur, droite, extrême droite only if it says so |
| PP, PSOE, Vox, Sumar, Podemos, Junts, ERC, PNV, Bildu, BNG | unchanged; le PP, le PSOE, le PNV, ERC and Vox without article |

People: Spanish spelling with accents (Pedro Sánchez, Alberto Núñez Feijóo);
King Felipe VI = le roi Felipe VI.

Places: Madrid, Barcelone, Catalogne, Andalousie, Communauté valencienne (region),
Valence (city), Alicante, Pays basque, Navarre, Galice, Asturies, Cantabrie,
La Rioja, Aragon, Castille-et-León, Castille-La Manche, Estrémadure, Murcie
(Région de Murcie), Baléares, Canaries, Ceuta, Melilla, Séville, Saragosse,
Malaga, Bilbao, Saint-Sébastien, Palma, Las Palmas, Tenerife, Majorque,
Minorque, Ibiza, Grande Canarie, Gijón, La Corogne, Gérone, Lérida, Cordoue,
Grenade, Cadix, Saint-Jacques-de-Compostelle.

Prepositions: en Catalogne, en Andalousie, au Pays basque, aux Baléares, aux
Canaries, dans les Asturies, dans la Communauté valencienne, dans la région de
Murcie, dans La Rioja, à Madrid, à Ceuta, à Melilla.

Companies, media and brands stay as they are: Mercadona, Idealista, Renfe,
Iberdrola, El País.

## Calculator terms

One word per thing in all calculators, amount pages and JS strings. The short
form is for labels, table heads and buttons.

| English | French | Short / note |
|---|---|---|
| net revenue (autónomo: income after business expenses) | bénéfice; at first mention "bénéfice, c’est-à-dire recettes moins dépenses professionnelles" | never "chiffre d’affaires" |
| take-home, net pay | net; ce qu’il vous reste | Net |
| gross salary | salaire brut | Brut |
| payslips a year | versements par an : 12 ou 14 | |
| Social Security (what you pay) | cotisations sociales | Cotisations |
| autónomo quota | cotisation d’autónomo; normale / réduite | Cotisation |
| MEI levy | supplément MEI | |
| bracket (SS and IRPF) | tranche | |
| state / regional part, half | part de l’État / part régionale | État / Région |
| effective / marginal rate | taux effectif / taux marginal | |
| taxable base | base imposable | |
| personal minimum | abattement personnel (mínimo personal) | Abattement |
| payslip withholding | retenue IRPF sur salaire | Retenue |
| Renta refund / payment | remboursement / solde à payer | |
| cash-on-cash | rendement des fonds propres (cash-on-cash) | Cash-on-cash |
| vacancy | vacance locative | Vacance |
| closing costs / purchase tax | frais d’achat / taxe à l’achat | |
| cash needed up front | apport nécessaire | Apport |
| equity | part du logement qui vous appartient (valeur moins capital restant dû) | |
| rental reduction (art. 23.2) | abattement pour location | |
| contracted power / power term | puissance souscrite / terme de puissance | Puissance |
| flat / time-of-use tariff | tarif unique / tarif horaire | |
| punta / llano / valle | heures pleines / intermédiaires / creuses | valle includes weekends |
| electricity tax | taxe sur l’électricité | |
| individual autónomo / company director | autónomo classique / autónomo avec société | |

## Files

| What | Source | French |
|---|---|---|
| Digests | `data/digests/<date>.json` | `data/digests_fr/<date>.json` |
| Articles | `data/articles/<slug>.md` | `data/articles_fr/<slug>.md` |
| Article graphics | `templates/partials/article-graphics/<slug>/<name>.html` | `…/<slug>/fr/<name>.html` |
| Quizzes | `data/quizzes/de/<slug>.json` (overlay shape) | `data/quizzes/fr/<slug>.json` |
| Election data | `data/election-2026/de/` (overlay shape) | `data/election-2026/fr/` |
| Static pages | `templates/<name>`, wiring as in `templates/de/<name>` | `templates/fr/<name>` |
| UI strings, amount pages | `lang_de.py` | `lang_fr.py` |
| Calculator page copy | inline in `templates/calculator-*.html` | `templates/calc-copy/fr/*.html` |
| Calculator JS strings | `static/js/<calc>-de.js` | `static/js/<calc>-fr.js` |
