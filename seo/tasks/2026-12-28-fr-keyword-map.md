# French edition: keyword and meta map

For translators and the editor. Read `.claude/fr-style-guide.md` first; it wins on terms, voice and typography.

Method (28 Dec 2026): web search with French queries, Google Suggest (hl=fr, gl=fr), titles of ranking pages. **Search volumes: not measured.** Queries are wording to aim for, not proven demand. "(SERP)" marks wording seen in ranking pages but not in Suggest; "(ours)" marks wording seen in neither.

## Glossary conflicts

Titles, descriptions and H1 below follow the glossary. Where searchers use another word:

| Searchers and press say | Glossary says | What to do |
|---|---|---|
| "frais de notaire espagne" (many Suggest variants, also "simulation frais de notaire espagne"), meaning all purchase costs | frais d’achat | Keep "frais d’achat" for the total. "Frais de notaire" only for the notary’s own fee, as in the calculator description below. |
| "auto entrepreneur espagne" (many variants) | never equate with autónomo | Not used. A sentence on the difference would be a new fact, so it needs the user’s decision. |
| "rentabilité locative espagne" (Suggest, most ranking titles); "rendement locatif espagne" also in Suggest | rendement locatif | Titles and H1 keep "rendement". One exception proposed: "rentabilité locative" once, in the calculator hub’s meta description. |
| "élections législatives en Espagne" (most press titles) | élections générales, never "législatives" | "Élections Espagne 2026" in the title, which is also the main Suggest wording; "élections générales" in the text. |
| "smic espagne 2026 / 2027 / net" | salaire minimum (SMI) | Keep "salaire minimum (SMI)". No "SMIC". |
| "encadrement des loyers" (press) | plafonnement des loyers | Keep the glossary. |
| "immigration espagne" (many variants), hardly "migration" | category name not in the glossary | Title and H1 of the category say "Immigration"; the menu name may stay "Migrations". |

Also:

- The glossary has no word for "calculator". Queries say **simulateur** ("simulateur salaire espagne", "simulateur frais achat immobilier espagne"). Use "simulateur" everywhere, not "calculateur" or "calculatrice".
- Searchers type "autonomo" without accent. Keep "autónomo"; no unaccented copies.

## Rules for all pages

- Titles, descriptions and H1 below are final copy, no-break spaces included: copy, do not retype. `{…}` are build values.
- "| Spanified" / "| L’Espagne au quotidien" appears only where shown. No template may append another suffix.
- A year appears only on pages whose figures or event belong to it: calculator H1 (`{calc_year}`, added by the template at the end), net salary hub title, autónomo article, election.
- Keep "Espagne" in every title, H1 or first sentence. Never address one country only: Suggest shows "pour un français" often, but also "pour un belge", "un suisse", "un canadien", "un algerien".
- Answer first: the first paragraph under H1 answers the primary query in 2-3 sentences.
- Give the Spanish term once, in brackets, as the glossary says (ITP, autónomo, PVPC): people search the Spanish word too.
- "net" and "brut" after an amount stay invariable: "1 624 € net", "30 000 € brut".
- Each /fr/ page: self canonical, `lang="fr"`, reciprocal hreflang with every indexable language twin + `x-default` (English).
- **`/fr/archive/` and every edition are noindex for now** (owner's decision, 28 Dec 2026), as in German; the archive copy below is for the day they open. **`/fr/category/` is indexed**: listed in the sitemap, copy below.
- No mention of or links to English videos or the podcast. No subscriber or reader counts.

## Home and calculator hubs

| URL | Primary; secondary; intent | Title | Meta description | H1 |
|---|---|---|---|---|
| `/fr/` | **actualités espagne**; actualités espagne aujourd’hui; info espagne; news espagne; actualité espagnole en français (ours). Daily news, partly navigational | Actualités Espagne en français \| L’Espagne au quotidien | L’actualité espagnole en français, chaque matin : logement, impôts, visas, travail. À lire en ligne ou à recevoir gratuitement par e-mail. | L’actualité de l’Espagne en français, chaque matin |
| `/fr/calculators/net-salary` | **salaire net espagne**; simulateur salaire brut net espagne; calcul salaire espagne brut net; salaire net espagne 2026. Tool | Salaire net en Espagne {calc_year} : simulateur brut-net | Votre salaire net en Espagne : cotisations et IRPF, remboursement de la Renta, toutes les régions, 12 ou 14 versements, famille et loi Beckham. | Simulateur de salaire net en Espagne {calc_year} |
| `/fr/calculators/autonomo-tax` | **autonomo espagne**; cotisation autonomo espagne; impots autonomo espagne; independant espagne. Tool | Simulateur autónomo Espagne : cotisation, IRPF et net | Combien paie un travailleur indépendant en Espagne ? Calculez cotisation d’autónomo et IRPF selon la région, le bénéfice et la famille. Gratuit. | Simulateur d’impôts pour autónomos en Espagne {calc_year} |
| `/fr/calculators/property-buying-cost` | **frais achat immobilier espagne**; simulateur frais achat immobilier espagne; frais de notaire espagne; taxe achat immobilier espagne. Tool | Frais d’achat immobilier en Espagne : simulateur ITP, IVA | Calculez les frais d’achat d’un logement en Espagne : droits de mutation (ITP), IVA ou IGIC, AJD, frais de notaire et de registre, par région. | Simulateur de frais d’achat immobilier en Espagne {calc_year} |
| `/fr/calculators/rental-yield` | **rentabilité locative espagne**; rendement locatif espagne; investissement locatif espagne. Tool, investment check | Rendement locatif en Espagne : simulateur brut et net | Rentabilité locative en Espagne : rendement brut et net, cash-flow et TRI après IBI, ITP, prêt immobilier et impôts, non-résidents compris. | Simulateur de rendement locatif en Espagne {calc_year} |
| `/fr/calculators/electricity-bill` | **prix électricité espagne**; facture électricité espagne; comparateur fournisseur électricité espagne; prix électricité espagne kwh. Tool, comparison | Facture d’électricité en Espagne : simulateur et tarifs | Estimez votre facture d’électricité en Espagne : puissance, kWh, taxes et IVA. Comparez Naturgy, Octopus et Iberdrola, PVPC et marché libre. | Simulateur de facture d’électricité en Espagne {calc_year} |

## Amount pages (patterns)

Set in `lang_fr.py`. Each description carries figures computed for that amount, so pages are not near-duplicates. Keep the same data blocks as English. No "| Spanified" suffix and no year in titles (year stays in H1 and answer). Money as `30 000 €` with no-break spaces. Lengths were checked with the longest amounts in `data/*-pages.json`; check again in the build: title ≤60, description ≤155.

| Page type; query; intent | Title | H1 | Meta description |
|---|---|---|---|
| Salary, annual; «30000 brut en net espagne» (Suggest). How much is left | {amount} brut par an en Espagne : {net} net par mois | {amount} brut par an en Espagne : {net} net par mois ({calc_year}) | {amount} brut par an, c’est environ {net} net par mois sur 12 versements, {payslip14} sur 14 plus les pagas extra. Madrid, sans enfant, et par région. |
| Salary, monthly; «2000 euro brut en net espagne» (Suggest). How much is left | {amount} brut en net en Espagne : {net} par mois | {amount} brut par mois en net en Espagne : {net} ({calc_year}) | {amount} brut par mois ({gross} par an) font environ {net} net en Espagne, après cotisations et IRPF. Calcul pour Madrid, comparaison par région. |
| Autónomo, annual profit; autonomo {amount} net (ours). What is left | Autónomo : {amount} de bénéfice, {net} net par mois | Autónomo en Espagne avec {amount} de bénéfice : {net} net par mois ({calc_year}) | Sur {amount} de bénéfice par an, il reste à un autónomo environ {net} par mois après cotisation et IRPF. Exemple à Madrid, avec ou sans tarifa plana. |
| Autónomo, monthly target; gagner {target} net autonomo espagne (ours). Required profit | Autónomo en Espagne : quel bénéfice pour {target} net ? | Quel bénéfice faut-il à un autónomo pour gagner {target} net par mois ? ({calc_year}) | Pour {target} net par mois, un autónomo a besoin d’environ {revenue} de bénéfice par an en Espagne. Avec cotisation, IRPF et tarifa plana. |
| Rental yield by price; appartement {price} espagne rentabilité (ours). Investment check | Appartement à {price} en Espagne : loyer et rendement | Rendement locatif d’un appartement à {price} en Espagne ({calc_year}) | Appartement à {price}, loyer de {rent} par mois : {gross} brut, environ {netyield} net à Madrid. Loyer nécessaire pour un rendement de 4 à 8 %. |

`{amount}` in the salary monthly row is the plain amount (`amount_eur`), not `amount_label`, which already ends in "/mois".

## Archive

| URL; primary; intent | Title | Meta description | H1 |
|---|---|---|---|
| `/fr/archive/`: **actualités espagne**; actualite espagne 2026. Browse past days | Actualités d’Espagne en français : les archives | Toutes les éditions de « L’Espagne au quotidien » : l’actualité espagnole résumée chaque jour en français, d’après la presse du pays. | Archives |

- Page 2 and up: title and H1 + ` – page {n}`, description + ` Page {n}.` Both still fit.
- The H1 key `"Archive"` is shared with other places, so it stays short. Subtitle ("Every edition of the Spain Daily digest."): «Toutes les éditions de la newsletter « L’Espagne au quotidien ».»

## Single editions

`/fr/archive/<date>`. Title and description are assembled in `build.py` (`digest_meta_title`, `digest_meta_description`) from the edition’s `subject` and story titles; the H1 is in `templates/digest.html`. Translate these keys in `lang_fr.py`:

| English key | French |
|---|---|
| `Spain News in English` | Actualités Espagne |
| `Spain News in English, {day}` | Actualités Espagne, {day} |
| `Spain News {day}` | Actualités Espagne, {day} |
| `Spain News {day}, {year} \| Spain Daily Digest` | Actualités du {day} {year} \| L’Espagne au quotidien |
| `Spain news, {date}: {title}` | Espagne, {date} : {title} |
| `; plus {n} more stories` | ` ; et {n} autres infos` |
| `Spain Daily Digest for {date} — the day's top news from Spain, summarized in English.` | « L’Espagne au quotidien », {date} : l’essentiel de l’actualité espagnole du jour, résumé en français. |
| `Spain Daily Digest:` (H1, the date follows) | L’Espagne au quotidien : |

Result:

- Title: `{subject} | Actualités Espagne`. With the date when two editions share a subject: `{subject} | Actualités Espagne, 28 déc.` Without a subject: `{first story} | Actualités Espagne, 28 déc.`
- Description: `Espagne, 28 décembre 2026 : {story 1} ; {story 2} ; et {n} autres infos`
- H1: `L’Espagne au quotidien : 28 décembre 2026`

For whoever translates `data/digests_fr`:

- `subject` is the search title. Put the main story first, with names and nouns people search (Renfe, loyers, salaire minimum), no teaser. Aim for 39 characters: the whole title then stays within 60. The code only cuts at 82, so a longer subject is allowed, but its first 50 characters must make sense alone.
- Story titles feed the description: keep the first two under about 55 characters each. No full stop at the end.
- A subject must not repeat an earlier edition’s.

For the developer: `digest_meta_description` joins stories with a hard-coded `"; "`. French needs a no-break space before the semicolon. The code’s limit is 157 characters, not 155; harmless.

## Categories

Set `CATEGORY_META` (title, description) and `CATEGORY_H1` in `lang_fr.py`. The pages list news items, so titles name the topics and promise no guide or calendar.

| Slug; primary; secondary | Title | Meta description | H1 |
|---|---|---|---|
| `property`: **immobilier espagne**; prix immobilier espagne (SERP); acheter en espagne | Immobilier en Espagne : prix, crédit et lois \| Spanified | L’actualité de l’immobilier en Espagne : prix par région, plafonnement des loyers, lois sur le logement, crédit. Pour acheteurs et propriétaires. | Immobilier en Espagne |
| `economy`: **économie espagne** (SERP); inflation espagne; croissance espagne (SERP) | Économie en Espagne : inflation, emploi, PIB \| Spanified | L’économie espagnole expliquée simplement : croissance, inflation, salaires, données de la Banque d’Espagne. Ce qui change vos prix et votre épargne. | Économie en Espagne |
| `politics`: **politique espagne**; politique espagne 2026; politique espagne gouvernement | Politique en Espagne : lois et élections \| Spanified | La politique espagnole sans le bruit : alliances, élections régionales, nouvelles lois, relations avec l’UE. Ce que Madrid décide et ce que ça change. | Politique en Espagne |
| `work`: **travailler en espagne**; salaire minimum espagne; smic espagne 2027 | Travailler en Espagne : salaire minimum, droits \| Spanified | Le travail en Espagne : embauches, salaire minimum (SMI), droits des salariés, grèves et réformes. Pour ceux qui y travaillent ou qui y pensent. | Travailler en Espagne |
| `visa`: **visa nomade digital espagne**; nie espagne; titre de séjour espagne (SERP) | Visas et séjour en Espagne : NIE, TIE, règles \| Spanified | Visas et titres de séjour en Espagne : visa nomade digital, loi Beckham, NIE et carte TIE, nouvelles règles. La paperasse, expliquée clairement. | Visas et titres de séjour en Espagne |
| `health`: **santé espagne**; système de santé espagne (SERP); listes d’attente espagne (SERP) | Santé en Espagne : SNS et listes d’attente \| Spanified | La santé en Espagne : système public (SNS), listes d’attente, nouveaux traitements et alertes sanitaires. Des infos pratiques quand on vit sur place. | Santé en Espagne |
| `migration`: **immigration espagne**; immigration espagne 2026; immigration espagne régularisation | Immigration en Espagne : arrivées et politique \| Spanified | Immigration en Espagne : chiffres des arrivées, régularisation, intégration, services consulaires et parcours de ceux qui arrivent ou qui partent. | Immigration en Espagne |
| `taxes`: **impôts espagne** (SERP); impot sur le revenu espagne; déclaration de revenus espagne (SERP) | Impôts en Espagne : IRPF, Renta et échéances \| Spanified | Les impôts en Espagne expliqués simplement : tranches de l’IRPF, dates de la Renta et du modelo 720, déductions, réformes. Combien payer et quand. | Impôts en Espagne |
| `events`: **jours fériés espagne** (SERP); fêtes espagne (SERP); grève espagne (SERP) | Fêtes, jours fériés et grèves en Espagne \| Spanified | Ce qui se passe en Espagne : jours fériés, fêtes, grèves qui touchent les voyageurs, grands rendez-vous culturels. La vie du pays, en bref. | Événements en Espagne |
| `housing`: **louer en espagne**; loyer espagne; droit locataire espagne; loi logement espagne | Louer en Espagne : loyers, droits du locataire \| Spanified | Louer et se loger en Espagne : prix des loyers, droits des locataires (LAU), expulsions, plans logement des régions. Ce qui protège les locataires. | Louer et se loger en Espagne |

- Suggest for "visa espagne" is mostly tourist visas for Algeria, Morocco and Tunisia. This page does not serve that intent, so its title says "séjour".
- `property` is about buying, prices and credit; `housing` about renting. Keep the visible `CATEGORY_DESCRIPTIONS` texts on the same split; they must not copy the meta descriptions.
- Fallback key `{name} News in Spain, in English — Spanified`: `{name} en Espagne : actualités en français | Spanified`.

## Articles

Title = `meta_title`, H1 = `title` in `data/articles_fr/<slug>.md`.

| Slug (`/fr/articles/…`); primary; secondary; intent | Title | Meta description | H1 |
|---|---|---|---|
| `autonomo-taxes-spain`: **autonomo espagne**; statut autonomo espagne; imposition autonomo espagne; cotisation autonomo espagne. Guide | Autónomo en Espagne 2026 : cotisations et impôts expliqués | Travailleur indépendant en Espagne : 15 tranches de cotisation, IRPF, IVA, modelos 130 et 303, déductions et tarifa plana 2026, avec un exemple. | Autónomo en Espagne : le guide des impôts et des cotisations 2026 |
| `spain-property-guide`: **acheter en espagne**; acheter appartement espagne; acheter maison espagne; acheter en espagne non-résident. Guide | Acheter en Espagne : étapes, frais, impôts et crédit | Acheter un appartement ou une maison en Espagne : étapes, 8 à 12 % de frais, NIE, nota simple, arras, prêt immobilier, ITP ou IVA, coûts annuels. | Acheter, posséder et vendre un logement en Espagne : le guide complet |
| `spain-housing-crisis`: **crise du logement espagne**; pourquoi crise du logement en espagne; causes de la crise du logement en espagne. Explainer | Crise du logement en Espagne : causes et solutions | Pourquoi les loyers montent en Espagne : 750 000 logements manquants, peu de logement social, trop peu de chantiers. Les leçons d’Auckland et Vienne. | Crise du logement en Espagne : les causes et ce qui a marché ailleurs |
| `spain-election-2026-promises`: **élections espagne 2026**; election espagne 2026 resultat; elections espagne 29 novembre. News explainer | Élections Espagne 2026 : résultats et promesses des partis | Le PP et Vox ont la majorité. 865 promesses de 12 partis évaluées : ce qui est réaliste sur le logement, les impôts et l’immigration, avec sources. | Élections 2026 en Espagne : ce que les partis promettent et ce qui est réaliste |
| `how-spain-is-governed`: **système politique espagnol** (SERP); politique en espagne; politique espagne gouvernement. Explainer | Système politique espagnol : roi, Cortes, gouvernement | Le système politique espagnol en schémas : roi, Congrès et Sénat, lois et décrets-lois, choix du président du gouvernement, tribunaux, régions. | Le système politique espagnol : roi, Parlement et président du gouvernement |
| `how-spain-votes`: **mode de scrutin espagne**; système électoral espagnol (SERP); méthode d’hondt (SERP). Explainer | Mode de scrutin en Espagne : d’Hondt, listes et Sénat | Comment vote l’Espagne : deux bulletins, 52 circonscriptions, listes bloquées, méthode d’Hondt pas à pas, Sénat, et qui a le droit de voter. | Comment vote l’Espagne : mode de scrutin, méthode d’Hondt et Sénat |
| `switching-electricity-provider-spain`: **fournisseur électricité espagne**; comparateur fournisseur électricité espagne; changer de fournisseur d’électricité en espagne (ours). How-to, first person | Changer de fournisseur d’électricité en Espagne \| Spanified | Changer de fournisseur d’électricité en Espagne, testé pour de vrai : l’appel, la facture expliquée et le comparateur gratuit de la CNMC. | Changer de fournisseur d’électricité en Espagne et payer vraiment moins |

### H2/FAQ to phrase as questions

Change only these; other headings translate normally. FAQ questions must match the visible text and the FAQ JSON-LD exactly. Add no facts.

| Article | Headings / FAQ wording |
|---|---|
| autonomo | H2: «Qui est autónomo en Espagne ?»; «Combien coûte la cotisation d’autónomo ?»; «Que peut déduire un autónomo ?». FAQ: «Combien d’impôts paie un autónomo en Espagne ?», «À combien s’élève la cotisation d’autónomo en 2026 ?», «Faut-il une gestoría quand on est autónomo ?», «Les titulaires du visa nomade digital paient-ils les impôts des autónomos ?» |
| property | H2: «De combien d’argent avez-vous vraiment besoin ?»; «Comment se passe un achat immobilier en Espagne ?»; «Le prix est-il juste ?»; «Quels documents vérifier avant d’acheter ?»; «Combien coûte un logement en Espagne chaque année ?». FAQ: «Un étranger peut-il acheter un logement en Espagne ?», «Quels sont les frais d’achat d’un logement en Espagne ?», «Quels impôts paie chaque année un propriétaire en Espagne ?» |
| housing | H2: «Pourquoi les loyers sont-ils si chers en Espagne ?» (for "Why it happened"); «Combien de logements manque-t-il en Espagne ?»; «Pourquoi l’Espagne a-t-elle si peu de logements sociaux ?». FAQ: «Pourquoi le logement est-il si cher en Espagne ?», «Les locations touristiques sont-elles responsables des loyers élevés ?», «Quand les loyers vont-ils baisser en Espagne ?» |
| election | H2: «Qui a gagné les élections en Espagne ?» (result section, keep "Le PP et Vox ont la majorité" as its first sentence); «Qu’est-ce que ça change pour vous ?». FAQ: «Les étrangers peuvent-ils voter aux élections générales en Espagne ?», «Quels partis veulent supprimer la loi Beckham ?» |
| governed | H2: «Quels sont les pouvoirs du roi ?»; «Comment est choisi le président du gouvernement ?»; «Comment une loi est-elle adoptée ?». FAQ: «Les Espagnols élisent-ils directement le président du gouvernement ?», «Que fait le roi d’Espagne ?», «Quelle est la différence entre le Congrès et le Sénat ?» |
| votes | H2: «Comment fonctionne la méthode d’Hondt ?»; «Comment le Sénat est-il élu ?»; «Pouvez-vous voter en Espagne ?». FAQ: «Combien de sièges compte le Congrès espagnol ?», «Les étrangers peuvent-ils voter en Espagne ?» |
| electricity | H2: «Comment lire une facture d’électricité espagnole ?». FAQ: «Y a-t-il des pénalités quand on change de fournisseur d’électricité en Espagne ?», «Faut-il parler parfaitement espagnol pour changer ?», «Comment savoir quel tarif est vraiment le moins cher ?» |

## Quizzes

The quiz template builds the title from the quiz `title`, so title = H1. In `lang_fr.py` map `"{title} — Spanified"` to `"{title}"`.

| URL; primary; secondary; intent | Title and H1 (`title` in `data/quizzes/fr/<slug>.json`) | Meta description (`meta_description`) |
|---|---|---|
| `/fr/quiz/ai-or-real`: **quiz espagne**; quiz sur l’espagne avec réponse; vrai ou faux espagne. Play, share | Vraie info ou invention de l’IA ? Le quiz Espagne | Dix infos venues d’Espagne : certaines sont vraies, les autres sortent tout droit d’une IA. Saurez-vous les démasquer ? Deux minutes suffisent. |
| `/fr/quiz/spanish-law-or-myth`: **lois insolites espagne** (SERP); loi bizarre en espagne; quiz espagne. Play, curiosity | Vraie loi espagnole ou pure invention ? Le quiz | Lois insolites d’Espagne : lesquelles existent vraiment, lesquelles avons-nous inventées ? Dix questions, deux minutes. |

The two quizzes aim at different queries; keep «lois insolites» off the AI quiz. "La moitié" is true on both if the quiz text needs it: each round draws five real and five invented items.

## Other pages

| URL; primary; secondary; intent | Title | Meta description | H1 |
|---|---|---|---|
| `/fr/articles/`: **vivre en espagne**; s’installer en espagne; vivre en espagne avantages et inconvénients. Browse guides | Vivre en Espagne : guides impôts, logement et quotidien | Des guides pour vivre en Espagne : électricité, impôts, statut d’autónomo, achat immobilier, crise du logement, élections. Concrets et clairs. | Guides pour vivre en Espagne |
| `/fr/subscribe`: **newsletter espagne**; info espagne; news espagne. Subscribe | Newsletter sur l’Espagne en français, gratuite \| Spanified | Newsletter gratuite sur l’Espagne, en français : l’essentiel en 5 minutes, un e-mail par jour. Désinscription à tout moment. | Recevez « L’Espagne au quotidien » |
| `/fr/about`: **l’espagne au quotidien**; spanified. Trust | À propos de L’Espagne au quotidien \| Spanified | Comment la presse espagnole devient un résumé de 5 minutes : nos sources, la relecture par un humain et nos règles sur l’usage de l’IA. | À propos de Spanified |
| `/fr/editor`: **Dmytro Shvechikov**. Trust | Dmytro Shvechikov, fondateur et rédacteur \| Spanified | Dmytro Shvechikov s’occupe de « L’Espagne au quotidien » : il choisit les infos, relit les résumés de l’IA et les compare aux articles d’origine. | Dmytro Shvechikov |
| `/fr/contact`. Navigational | Contact \| Spanified | Écrivez-nous : questions, corrections, avis, suggestions ou demandes de presse. Nous lisons tout et répondons en général sous quelques jours. | Écrivez-nous |
| `/fr/privacy`. Legal | Politique de confidentialité \| Spanified | Politique de confidentialité de Spanified : les données collectées (e-mail, statistiques avec votre accord), pourquoi, et vos droits selon le RGPD. | Politique de confidentialité |
| `/fr/cookies`. Legal | Politique de cookies \| Spanified | Les cookies et le stockage du navigateur utilisés par Spanified, ceux qui demandent votre accord et comment changer d’avis. | Politique de cookies |
| `/fr/terms`. Legal | Conditions d’utilisation \| Spanified | Conditions d’utilisation de Spanified : newsletter et site gratuits, contenus préparés avec l’IA, pas de conseil professionnel, usages autorisés. | Conditions d’utilisation |

"À propos de L’Espagne au quotidien" is the one place where "de" stands before the name; the guide asks to avoid it in running text.

`confirm`, `success`, `unsubscribe` and quiz result/signup pages are noindex: translate, no keyword work.

## Internal links (French to French)

1. `spain-property-guide` <-> `/fr/calculators/property-buying-cost` («calculer les frais d’achat») and `/fr/calculators/rental-yield` («calculer le rendement locatif»).
2. `autonomo-taxes-spain` <-> `/fr/calculators/autonomo-tax` («simulateur autónomo»); calculator -> `net-salary` («comparer avec un salaire»).
3. `spain-housing-crisis` <-> `spain-property-guide` («acheter en Espagne»); crisis -> rental yield calculator.
4. `spain-election-2026-promises` <-> `how-spain-votes` («mode de scrutin en Espagne») <-> `how-spain-is-governed` («système politique espagnol»).
5. `switching-electricity-provider-spain` <-> `/fr/calculators/electricity-bill` («simulateur de facture d’électricité»).
6. Categories are indexed. Their cards to calculators and guides come from `CATEGORY_HUBS` in `build.py` (all categories except `health` and `events`); check that every card lands on the /fr/ twin.

Every internal link on a /fr/ page points to the /fr/ twin when it exists. Home links to the five calculator hubs, `/fr/articles/` and `/fr/archive/`.

## Cannibalisation risks

| Pages | Split |
|---|---|
| property guide vs buying-cost calculator vs `property` category | Guide: «acheter en Espagne» (process). Calculator: «frais d’achat», «simulateur». Category: «immobilier», news. "Simulateur" never in the guide title or H1. |
| autónomo article vs autónomo calculator vs amount pages | Article: «cotisations et impôts expliqués» (rules). Hub: «simulateur». Amount pages: one figure each. |
| housing crisis vs property guide vs `housing` category | Crisis: «crise du logement». Guide: buying. Category: «louer», news. |
| governed vs votes vs election vs `politics` category | Governed: «système politique». Votes: «mode de scrutin». Election: «élections 2026». Category: «politique en Espagne». |
| electricity article vs electricity calculator | Article: «changer de fournisseur». Calculator: «facture», «prix», «simulateur». |
| `work` category vs net salary calculator | Category: «travailler», «salaire minimum». Calculator: «salaire net». |
| `taxes` category vs autónomo article | Category: «impôts en Espagne», news. Article: «autónomo» only. |
| salary annual vs monthly amount pages | Annual titles say "brut par an", monthly "brut en net". |
| rental hub vs price pages | Only the hub uses "simulateur". |
| home vs archive vs editions vs subscribe | Home: «Actualités Espagne en français». Archive: «les archives». Editions: the day’s stories first. Subscribe: «newsletter». |
