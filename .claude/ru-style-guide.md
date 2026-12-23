# Russian edition: style guide and glossary

For everyone who writes or edits Russian copy for spanified.com/ru/. English is
the source of truth for facts; the Spanish twin is the reference for official
Spanish terms.

## Reader and voice

- Reader: a Russian-speaking adult who lives in Spain or plans to move. From
  any country: never assume a Russian passport, rubles or "у нас в России".
- Address: «вы» in lower case. Friendly, plain, concrete. Short sentences.
- The author's name in Russian: **Дмитрий Швечиков**. Where he speaks himself, write the way
  people talk: short sentences, everyday words, no office Russian.
- The site author writes in the first person, masculine ("я покупал"). His own
  Russian is the tone sample: see the property guide in `data/articles_ru/`.
- Translate meaning, not words. If a Russian speaker would not say it, rewrite
  it. No calques: «сделать смысл», «в терминах», «имеет место», «является»
  as a filler, «данный», chains of nouns in the genitive.
- No officialese, no advertising clichés, no exclamation marks unless the
  source needs one. No rhetorical "не просто X, а Y".
- Jokes and wordplay (quizzes above all): find a Russian joke that works, do
  not translate the English one word for word.
- Politics: neutral wording, exactly as strong as the source. Add nothing.

## Never change

Numbers, dates, rates, thresholds, law references, names of sources, URLs, HTML
tags, classes, ids, attributes, `{placeholders}`, Jinja code, `:::` directives,
slugs, frontmatter keys, JSON keys. Do not add facts. If the source looks
wrong, translate it as is and report it.

## Name of the edition

- Spain Daily (the newsletter/edition) = **«Испания за день»**; in titles and
  after a dash without quotes: `… | Испания за день`.
- Spanified stays Spanified (Latin, not declined).
- digest / edition = выпуск. archive = архив. newsletter = рассылка.

## No English media

The videos and the podcast are in English. Russian pages have no video embeds,
no podcast player, no links to YouTube or podcast platforms, and no sentences
that mention them ("watch the video below", "смотрите видео"). Drop the
`::: video …` directives and any such sentence. Links to Spanish or English
official sources and press stay.

## Typography

- Quotes «ёлочки», nested „лапки“. Dash: em dash with spaces ( — ), used only
  where Russian grammar wants it. Ranges: 10–15 with an en dash, no spaces.
- Use «ё» consistently: счёт, расчёт, ещё, всё (when it is "everything").
- Money: `300 000 €`, `5 101,20 €`, `1,5 млн €`. Thousands: no-break space
  (U+00A0) from 1 000 up; decimal comma; no-break space before € and кВт·ч.
- Percent: `10%`, `6,5%`, no space (the author's habit).
- Dates: 22 декабря 2026 года; short: 22 дек. 2026.
- Plurals: 1 новость, 2 новости, 5 новостей.
- Headings and titles in sentence case, no full stop.

## Spanish terms

Rule: Russian meaning first, the Spanish term in brackets the first time on the
page, because the reader will meet it in documents: «налог на передачу
имущества (ITP)». After that use the short form readers really use.
Abbreviations stay Latin: ITP, IVA, IRPF, AJD, IGIC, IPSI, NIE, TIE, IBI, SMI,
PVPC, IPC, BOE, AEAT.

| Spanish / English | Russian |
|---|---|
| autónomo, self-employed | autónomo / autónomos (in Latin letters) or самозанятый; never «автономо» |
| cuota de autónomos | взнос autónomo (cuota) |
| tarifa plana | льготный взнос (tarifa plana) |
| Seguridad Social, Social Security | социальное страхование (Seguridad Social); взносы в Seguridad Social |
| IRPF, income tax | подоходный налог (IRPF), then IRPF |
| retención, withholding | удержание IRPF |
| Renta, declaración de la renta | годовая декларация (Renta), then Renta |
| IVA, VAT | НДС (IVA), then IVA |
| Hacienda, AEAT, Tax Agency | налоговая (Agencia Tributaria), then налоговая |
| gross / net salary | зарплата до вычета налогов (брутто) / на руки (нетто) |
| nómina, payslip | расчётный листок (nómina), then nómina |
| 12 / 14 pagas | 12 / 14 выплат в год |
| pagas extra | дополнительные выплаты (pagas extra) |
| Beckham law | закон Бекхэма |
| smi, minimum wage | минимальная зарплата (SMI) |
| comunidad autónoma, region | автономное сообщество; region/регион is fine |
| property, housing | жильё, недвижимость |
| resale / new build | вторичка, вторичный рынок / новостройка |
| arras | задаток (arras) |
| escritura | купчая (escritura) |
| notary / registry | нотариус / реестр недвижимости (Registro de la Propiedad) |
| gestoría | хестория (gestoría) |
| mortgage | ипотека |
| non-resident | нерезидент |
| rental yield gross / net | доходность аренды до расходов / чистая |
| cash flow, IRR | денежный поток, внутренняя норма доходности (IRR) |
| landlord / tenant | собственник / арендатор |
| holiday let, tourist rental | туристическая аренда |
| stressed area, zona tensionada | зона с напряжённым рынком жилья (zona tensionada) |
| okupas | окупас, захватчики жилья |
| electricity bill | счёт за электричество |
| potencia contratada | подключённая мощность (potencia contratada) |
| free market / regulated tariff | свободный рынок / регулируемый тариф (PVPC) |
| residence permit, TIE | ВНЖ, карта TIE |
| nationality, citizenship | гражданство |
| digital nomad visa | виза цифрового кочевника |
| Congress / Senate / Cortes | Конгресс депутатов / Сенат / Генеральные кортесы |
| prime minister (Spain) | премьер-министр |
| decree-law | королевский декрет-закон |
| Supreme / Constitutional Court | Верховный суд / Конституционный суд |
| Guardia Civil | Гражданская гвардия |
| PP, PSOE, Vox, Sumar, Podemos | Latin: PP, PSOE, Vox, Sumar, Podemos |
| Junts, ERC, PNV, Bildu, BNG | Latin |

People: usual Russian press spelling (Педро Санчес, Альберто Нуньес Фейхоо,
Сантьяго Абаскаль, Исабель Диас Аюсо, Хуанма Морено, Йоланда Диас, Карлес Пучдемон).

Places: Мадрид, Барселона, Каталония, Андалусия, Валенсийское сообщество,
Аликанте, Страна Басков, Наварра, Галисия, Астурия, Кантабрия, Ла-Риоха,
Арагон, Кастилия и Леон, Кастилия-Ла-Манча, Эстремадура, Мурсия, Балеарские
острова, Канарские острова, Сеута, Мелилья, Севилья, Сарагоса, Малага, Бильбао,
Сан-Себастьян, Пальма, Лас-Пальмас, Тенерифе, Хихон, Ла-Корунья, Жирона, Лерида.

Companies, media and brands stay Latin: Mercadona, Idealista, Renfe, Iberdrola,
El País.

## Calculator terms

One word per thing in all calculators, amount pages and JS strings. The short
form is for labels, table heads and buttons.

| English | Russian | Short / note |
|---|---|---|
| net revenue (autónomo: income after business expenses) | прибыль; at first mention «прибыль, то есть доход после расходов» | never «чистая выручка»: выручка is turnover before expenses |
| take-home, net pay | на руки; сумма на руки | На руки |
| gross salary | зарплата брутто | брутто |
| payslip (document) / payslips a year | расчётный листок (nómina) / выплаты: 12 или 14 выплат | |
| extra payslips, pagas extra | дополнительные выплаты | доп. выплаты |
| Social Security (what you pay) | взносы в Seguridad Social | Взносы |
| autónomo quota | взнос autónomo (cuota); обычный / льготный взнос (tarifa plana) | Взнос |
| MEI levy | сбор MEI | |
| bracket (SS and IRPF) | ступень | |
| state / regional part, half | государственная / региональная часть, половина | Гос. / Рег.; not «общая» |
| effective / marginal rate | эффективная / предельная ставка | |
| taxable base | налоговая база | |
| personal minimum | личный необлагаемый минимум, then личный минимум | |
| payslip withholding | удержание IRPF из зарплаты | |
| Renta refund / payment | возврат / доплата по Renta | |
| gross / net yield | доходность до расходов / чистая доходность | До расходов / Чистая |
| cash flow | денежный поток | |
| cash-on-cash | доходность вложенных денег (cash-on-cash) | Cash-on-cash |
| vacancy | простой | |
| community fee | взнос на содержание дома (comunidad) | Comunidad |
| closing costs / purchase tax | расходы на сделку / налог на покупку | |
| cash needed up front | сколько своих денег нужно | Нужно своих денег |
| equity | капитал в жилье (стоимость минус остаток ипотеки) | |
| rental reduction (art. 23.2) | вычет по аренде | |
| AJD, stamp duty | гербовый сбор (AJD), then AJD | |
| contracted power / power term | подключённая мощность / плата за мощность | Мощность |
| flat / time-of-use tariff | единый тариф / тариф по часам | |
| punta / llano / valle | пик / полупик / вне пика | valle is not «ночь»: it includes weekends |
| electricity tax | налог на электричество | not «спецналог» |
| individual autónomo / company director | обычный autónomo / директор своей компании | |

## Files

| What | Source | Russian |
|---|---|---|
| Digests | `data/digests/<date>.json` | `data/digests_ru/<date>.json` |
| Articles | `data/articles/<slug>.md` | `data/articles_ru/<slug>.md` |
| Article graphics | `templates/partials/article-graphics/<slug>/<name>.html` | `…/<slug>/ru/<name>.html` |
| Quizzes | `data/quizzes/es/<slug>.json` (overlay shape) | `data/quizzes/ru/<slug>.json` |
| Election data | `data/election-2026/es/` (overlay shape) | `data/election-2026/ru/` |
| Static pages | `templates/<name>`, `templates/es/<name>` | `templates/ru/<name>` |
| UI strings, amount pages | `lang_es` strings in `build.py` | `lang_ru.py` |
| Calculator page copy | inline in `templates/calculator-*.html` | `templates/calc-copy/ru/*.html` |
| Calculator JS strings | `static/js/<calc>-es.js` | `static/js/<calc>-ru.js` |
