"""German copy of the site: everything a reader of /de/ sees that is not in
templates/de/, templates/calc-copy/de/, static/js/*-de.js or the data/
translations. The registry entry in build.py (LANGS) points here.

Style and terms: .claude/de-style-guide.md.
  * STRINGS: the English text is the key; every {placeholder}, HTML tag and
    leading or trailing space stay as they are. None = not translated yet, the
    page shows the English text.
  * Counted text is {"one": "{n} Meldung", "other": "{n} Meldungen"}, picked by
    plural(n): 1 / everything else.
"""

import re

MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]
MONTHS_SHORT = ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli",
                "Aug.", "Sept.", "Okt.", "Nov.", "Dez."]


def plural(n):
    """Plural form of a STRINGS dict for the number n: "one" or "other"."""
    return "one" if n == 1 else "other"


# --- Keywords -----------------------------------------------------------------
# story_keywords of data/articles_de/*.md link a story to a guide. Write a
# keyword once, in the nominative singular and with its normal capitals:
#   * a noun ("Miete") matches in every case and number, with an umlaut plural
#     ("Markt": "Märkte") and as the first part of a compound ("Mietpreise").
#     Compounds that end in it ("Verkauf" for "Kauf") and -er plurals without
#     an umlaut ("Kinder") need their own keyword.
#   * a lower-case word is an adjective: "digitaler Nomade" also finds
#     "digitale Nomaden".
#   * abbreviations (TIE) and words of up to three letters match as written.
_LETTER = "[a-zß-ÿ]"
_WORD = re.compile(f"{_LETTER}+|[^a-zß-ÿ]+", re.I)
_ENDINGS = "(?:e[ns]?|n|s|se[ns]?|nen)?"
_UMLAUT_ENDINGS = "(?:e[nr]?|ern|n)?"
# The rest of a compound: three letters or more that are not a suffix making
# another word (Mieter, Rentner, Steuerung, Haushalt, Rentabilität).
_COMPOUND = rf"(?!n?er(?:n|s|in|innen)?\b|ung(?:en)?\b|halt|abil){_LETTER}{{3,}}"


def _noun_pattern(word):
    """Regex of one German noun. Its capital is matched as such, so "Steuer"
    does not find the verb "steuern"."""
    def form(stem, endings):
        return f"(?-i:{stem[0]}){stem[1:].replace('ó', '[oó]')}(?:{_COMPOUND}|{endings})"

    stem = word[0].upper() + re.sub("e$", "", word[1:].lower())
    out = form(stem, _ENDINGS)
    # The stem's last vowel, "au" counting as "a": Markt - Märkte, Haus - Häuser.
    vowel = re.search(r"(a(?=u)|[aou])u?[^aeiouyß-ÿ]+ß?$", stem, re.I)
    if vowel and not word.endswith("e"):
        i = vowel.start()
        umlaut = stem[:i] + stem[i].translate(str.maketrans("aouAOU", "äöüÄÖÜ")) + stem[i + 1:]
        out = f"(?:{out}|{form(umlaut, _UMLAUT_ENDINGS)})"
    return out


def keyword_pattern(keyword):
    """Regex source matching a story keyword in every form (see above)."""
    out = ""
    for part in _WORD.findall(keyword):
        if not re.match(_LETTER, part, re.I) or part.isupper() or len(part) <= 3:
            out += re.escape(part)
        elif part[0].isupper():
            out += _noun_pattern(part)
        else:
            out += re.sub(r"(?<=...)e[mnrs]?$", "", part) + "(?:e[mnrs]?)?"
    return out


# --- UI strings: the English text is the key ----------------------------------
STRINGS = {
    # Brand / breadcrumbs / navigation
    "Home": "Start",
    "Archive": "Archiv",
    # 404 page (swapped in by its script under /<lang>/)
    "Page not found — Spanified": "Seite nicht gefunden | Spanified",
    "Not found": "Nicht gefunden",
    "Lost in Spain?": "In Spanien verlaufen?",
    "This page doesn't exist (anymore).": "Diese Seite gibt es nicht (mehr).",
    "Here's the way back": "So findest du zurück",
    "Today's digest": "Aktuelle Ausgabe",
    "Page {n}": "Seite {n}",
    "Spain Daily Digest": "Spanien am Morgen",
    # Category display names (slug.capitalize() is the key)
    "Property": "Immobilien",
    "Housing": "Wohnen",
    "Economy": "Wirtschaft",
    "Politics": "Politik",
    "Work": "Arbeit",
    "Visa": "Visa",
    "Health": "Gesundheit",
    "Migration": "Migration",
    "Taxes": "Steuern",
    "Events": "Events",
    "Culture": "Kultur",
    "Science & nature": "Wissenschaft & Natur",
    "Around Spain": "Quer durch Spanien",
    "regional": "Regionen",
    "News": "Aktuelles",
    # Digest meta (digest_meta_title / digest_meta_description)
    "Spain News in English": "Spanien-News auf Deutsch",
    "Spain News in English, {day}": "Spanien-News auf Deutsch, {day}",
    "Spain News {day}": "Spanien-News vom {day}",
    "Spain News {day}, {year} | Spain Daily Digest": "Spanien-News {day} {year} | Spanien am Morgen",
    "Spain news, {date}: {title}": "Spanien-News, {date}: {title}",
    "; plus {n} more stories": {"one": "; dazu {n} weitere Meldung", "other": "; dazu {n} weitere Meldungen"},
    "Spain Daily Digest for {date} — the day's top news from Spain, summarized in English.": "„Spanien am Morgen“, {date}: die wichtigsten Nachrichten des Tages aus Spanien, auf Deutsch zusammengefasst.",
    # digest.html
    "Spain Daily Digest for {date} — the day's top stories from Spain, summarized in English.": "„Spanien am Morgen“, {date}: die wichtigsten Themen des Tages aus Spanien, auf Deutsch zusammengefasst.",
    "Spain Daily Digest:": "Spanien am Morgen:",
    "Edited by": "Redaktion:",
    "{n} story": "{n} Meldung",
    "{n} stories": {"one": "{n} Meldung", "other": "{n} Meldungen"},
    "◆ IMPORTANT": "◆ WICHTIG",
    "Explainer:": "Hintergrund:",
    "Calculator:": "Rechner:",
    "More news on this topic:": "Mehr zu diesem Thema:",
    "Sunday shopping reminder": "Einkaufen am Sonntag",
    "Mercadona is closed tomorrow": "Morgen hat Mercadona zu",
    "Most supermarkets in Spain shut on Sundays. If the fridge is looking empty, shop today.": "Die meisten Supermärkte in Spanien haben sonntags geschlossen. Wenn der Kühlschrank leer ist, geh heute noch einkaufen.",
    "Mercadona is closed today": "Heute hat Mercadona zu",
    "Corner shops, petrol-station stores and some city-centre supermarkets stay open.": "Geöffnet sind kleine Läden um die Ecke, Tankstellenshops und manche Supermärkte im Stadtzentrum.",
    "Enjoyed this digest? Share it with a friend.": "Hat dir die Ausgabe gefallen? Schick sie gern weiter.",
    "Tools and guides for today's news": "Rechner und Ratgeber zu den Nachrichten von heute",
    "This digest is based on real news, created with the help of AI and reviewed by a human.": "Die Zusammenfassungen beruhen auf echten Nachrichten, entstehen mithilfe von KI und werden von einem Menschen geprüft.",
    "More digests": "Weitere Ausgaben",
    "Copied!": "Kopiert!",
    # Share (partials/share.html, attach_share)
    "Share:": "Teilen:",
    "Share on {network}": "Auf {network} teilen",
    "Copy link": "Link kopieren",
    "Copy": "Kopieren",
    "{headline} — Spain Daily Digest": "{headline} | Spanien am Morgen",
    "{title} — via Spanified": "{title} | Spanified",
    # Subscribe CTA card (partials/cta-form-card.html)
    "Free · Every morning · 5-minute read": "Kostenlos · Jeden Morgen · 5 Minuten",
    "Spain's top news, in English, every morning": "Das Wichtigste aus Spanien, jeden Morgen auf Deutsch",
    "One short email a day — what happened in Spain and why it matters. Free, no spam, unsubscribe anytime.": "Eine kurze E-Mail am Tag: was in Spanien passiert ist und warum es wichtig ist. Kostenlos und ohne Spam.",
    "Join 1,000+ email subscribers · cancel anytime": "Eine E-Mail am Tag · jederzeit abbestellbar",
    "Subscribe free": "Kostenlos abonnieren",
    # Hub cards (hub_card, partials/hub-cards.html)
    "Calculator": "Rechner",
    "Guide": "Ratgeber",
    "Net Salary Calculator": "Brutto-Netto-Rechner",
    "Your payslip after IRPF and Social Security, and the Renta refund.": "Dein Netto nach Einkommensteuer (IRPF) und Sozialabgaben, samt Erstattung aus der Steuererklärung.",
    "Autónomo Tax Calculator": "Steuerrechner für Autónomos",
    "Social security quota and IRPF for the self-employed.": "Autónomo-Beitrag und Einkommensteuer (IRPF) für Selbstständige.",
    "Property Buying Cost Calculator": "Kaufnebenkosten-Rechner",
    "ITP, IVA/IGIC, AJD, notary and registry fees by region.": "Grunderwerbsteuer (ITP), Mehrwertsteuer, Stempelsteuer, Notar und Grundbuch nach Region.",
    "Rental Yield Calculator": "Mietrendite-Rechner",
    "Net yield, cash flow and IRR with resident and non-resident taxes.": "Nettomietrendite, Cashflow und IRR nach Steuern, für Residenten und Nichtresidenten.",
    "Electricity Bill Calculator": "Stromrechner",
    "PVPC and tariff comparison for your monthly bill.": "Deine monatliche Stromrechnung, mit dem regulierten Tarif (PVPC) und anderen im Vergleich.",
    "A {n}-minute read": {"one": "{n} Minute Lesezeit", "other": "{n} Minuten Lesezeit"},
    # archive.html
    "Spanish News in English: Daily Archive — Spain Daily": "Spanien-News auf Deutsch: Archiv | Spanien am Morgen",
    " — Page {n}": " – Seite {n}",
    "Browse every Spain Daily edition: Spanish news in English, summarized each day from the Spanish press.": "Alle Ausgaben von „Spanien am Morgen“: Nachrichten aus der spanischen Presse, jeden Tag auf Deutsch zusammengefasst.",
    " Page {n}.": " Seite {n}.",
    "Spain Daily archive": "Archiv von „Spanien am Morgen“",
    " — page {n}": " – Seite {n}",
    "Every edition of the Spain Daily digest.": "Alle Ausgaben von „Spanien am Morgen“.",
    "Latest": "Neu",
    "{n} news": {"one": "{n} Meldung", "other": "{n} Meldungen"},
    "No digests yet. Check back soon.": "Noch gibt es keine Ausgaben. Schau bald wieder vorbei.",
    "« First": "« Erste",
    "← Prev": "← Zurück",
    "Next →": "Weiter →",
    # category.html
    "{name} News in Spain, in English — Spanified": "{name} in Spanien: Nachrichten auf Deutsch | Spanified",
    "{name} news in Spain": "{name} in Spanien: Nachrichten",
    "{n} news · newest first · updated every morning": {"one": "{n} Meldung · neueste zuerst · jeden Morgen aktualisiert", "other": "{n} Meldungen · neueste zuerst · jeden Morgen aktualisiert"},
    "Get {name} news in your inbox every morning →": "Nachrichten zum Thema {name}, jeden Morgen per E-Mail →",
    "{name} in Spain: calculators and guides": "{name} in Spanien: Rechner und Ratgeber",
    "→ Read the full digest": "→ Ganze Ausgabe lesen",
    # Articles (article.html, articles.html, article_toc_html, load_articles)
    "Articles": "Ratgeber",
    "Articles — Spanified": "Leben in Spanien: Ratgeber zu Steuern, Wohnen, Alltag",
    "Spanified articles — practical guides to living in Spain: electricity, taxes, visas, property and everyday life.": "Ratgeber zum Leben in Spanien: Strom, Steuern, Selbstständigkeit, Immobilienkauf, Wohnungsmarkt und Wahlen. Konkret und verständlich.",
    "Spanified articles": "Ratgeber zum Leben in Spanien",
    "Practical guides to living in Spain — learned by doing.": "Praktisches für den Alltag in Spanien, aus eigener Erfahrung.",
    "No articles yet. Check back soon.": "Noch gibt es keine Ratgeber. Schau bald wieder vorbei.",
    "{n} min read": {"one": "{n} Min. Lesezeit", "other": "{n} Min. Lesezeit"},
    "By": "Von",
    "Dmytro Shvechikov": "Dmytro Shvechikov",
    "Founder and Editor": "Gründer und Redakteur",
    "In this guide": "Inhalt",
    "Frequently asked questions": "Häufige Fragen",
    "Key takeaway": "Das Wichtigste",
    "Good to know": "Gut zu wissen",
    "Related calculators and guides": "Passende Rechner und Ratgeber",
    "Found this useful? Share it with a friend.": "War das nützlich? Dann schick es gern weiter.",
    "Written from first-hand experience in Spain and reviewed by a human.": "Aus eigener Erfahrung in Spanien geschrieben und von einem Menschen geprüft.",
    # Home page (index.html). Adapt for the German edition: the digest is in
    # German, so "in English" claims do not carry over, and neither do
    # subscriber counts (the German list starts from zero).
    "Spain Daily: Spanish News in English | Spanified": "Spanien-News auf Deutsch: Spanien am Morgen | Spanified",
    "Spanish news in English, every morning: Spain Daily sums up Spain's top stories on rents, taxes, visas and jobs. Read online or by email. Free.": "Spanien-News auf Deutsch, jeden Morgen: das Wichtigste zu Miete, Steuern, Visa und Arbeit. Online lesen oder kostenlos per E-Mail.",
    "Spain Daily": "Spanien am Morgen",
    "Spanified Spain Daily": "Spanified: Spanien am Morgen",
    "Spain Daily newsletter": "Newsletter „Spanien am Morgen“",
    "Spanified: Spain Daily, a free morning newsletter with Spain's top news in plain English, plus calculators, quizzes and guides for life in Spain.": "Spanified: „Spanien am Morgen“, der kostenlose Newsletter mit den wichtigsten Nachrichten aus Spanien auf Deutsch, dazu Rechner, Quizze und Ratgeber für das Leben in Spanien.",
    "Free daily newsletter with Spain's top news in plain English, a 5-minute read.": "Kostenloser täglicher Newsletter auf Deutsch mit den wichtigsten Nachrichten aus Spanien, in 5 Minuten gelesen.",
    "Spain Daily digest": "Spanien am Morgen",
    "Spanish news in English: Spain Daily, every morning": "Nachrichten aus Spanien auf Deutsch, jeden Morgen",
    "Spain Daily by": "„Spanien am Morgen“ von",
    " is a daily digest of Spanish newspapers in English: your 5-minute catch-up on what's happening in Spain.": " fasst jeden Tag auf Deutsch zusammen, was in den spanischen Zeitungen steht. Nach fünf Minuten weißt du, was in Spanien los ist.",
    "Get Spain Daily by email": "Kostenlos abonnieren",
    "Read today's edition": "Heutige Ausgabe lesen",
    "Free. One email around 08:00 Madrid time, seven days a week. Join 1,000+ email subscribers, cancel anytime.": "Kostenlos. Eine E-Mail am Tag, gegen 08:00 Uhr Madrider Zeit, auch am Wochenende. Jederzeit abbestellbar.",
    "Read the full edition: {date}": "Ganze Ausgabe lesen: {date}",
    "Browse past editions": "Ältere Ausgaben",
    "How Spain Daily works": "So funktioniert „Spanien am Morgen“",
    "Spanish news sources": "spanische Quellen",
    "El País, El Mundo and 9 more": "El País, El Mundo und 9 weitere",
    "email in English": "E-Mail auf Deutsch",
    "Around 08:00 Madrid time, every day": "Jeden Tag gegen 08:00 Uhr Madrider Zeit",
    "minutes to read": "Minuten Lesezeit",
    "And you're up to speed on Spain": "Und du bist im Bild",
    "About Spain Daily": "Über „Spanien am Morgen“",
    "What is Spain Daily?": "Was ist „Spanien am Morgen“?",
    "Spain moves fast. Every morning we read the Spanish press cover to cover and hand you only the news that affects your life.": "In Spanien ändert sich vieles schnell. Wir lesen jeden Morgen die spanische Presse von vorn bis hinten, und du bekommst nur das, was dein Leben betrifft.",
    "What you get": "Was du bekommst",
    "A daily Spain news digest: short summaries in plain English, zero clickbait.": "Jeden Tag eine Ausgabe mit kurzen, verständlichen Zusammenfassungen, ohne Clickbait.",
    "What it covers": "Worum es geht",
    "Rents, taxes, visas, jobs and the other stories that change daily life here.": "Mieten, Steuern, Visa, Arbeit und alles andere, was den Alltag hier verändert.",
    "Who it's for": "Für wen",
    "People who live in Spain, are planning the move or are watching from afar.": "Du lebst in Spanien, planst den Umzug oder verfolgst das Land aus der Ferne.",
    "Spanish newspapers in English: what we read": "Spanische Zeitungen auf Deutsch: Was wir lesen",
    "Spain Daily is a newsletter, not a newspaper. We do not report the news ourselves: every day we aggregate the Spanish press, translate and summarize the stories in English, and link each one to its source.": "„Spanien am Morgen“ ist ein Newsletter, keine Zeitung. Eigene Berichte schreiben wir nicht. Wir werten jeden Tag die spanische Presse aus, fassen die Meldungen auf Deutsch zusammen und verlinken bei jeder die Quelle.",
    "Sources": "Quellen",
    "agency": "Agentur",
    "International news makes the cut only when it directly affects Spain. It is": "Internationales kommt nur vor, wenn es Spanien direkt betrifft. Du bekommst",
    "Spanish news in English": "Nachrichten aus Spanien auf Deutsch",
    ", built for the English-language reader who wants the Spanish press without reading it in Spanish.": ", ohne dass du dich selbst durch spanische Zeitungen arbeiten musst.",
    "How Spain Daily is made": "Wie „Spanien am Morgen“ entsteht",
    "How it works": "So entsteht eine Ausgabe",
    "We aggregate the Spanish press": "Wir werten die spanische Presse aus",
    "National dailies, wires and regional titles. We pick what affects your life: rents, taxes, visas, jobs.": "Überregionale Zeitungen, Agenturen und Regionalpresse. Wir wählen aus, was dein Leben betrifft: Mieten, Steuern, Visa, Arbeit.",
    "We summarize in plain English": "Wir fassen zusammen",
    "Short factual briefs with links to the sources, AI-assisted and checked by": "Kurz, sachlich und mit Links zu den Quellen. KI hilft beim Zusammenfassen und übersetzt ins Deutsche. Die Zusammenfassungen prüft",
    "the editor": "der Redakteur",
    " before every send.": " vor jedem Versand.",
    "You read it in 5 minutes": "Du liest fünf Minuten",
    "In your inbox around 08:00 Madrid time, seven days a week.": "Gegen 08:00 Uhr Madrider Zeit in deinem Postfach, sieben Tage die Woche.",
    "Who makes the digest": "Wer dahintersteckt",
    "Founder and editor, based in Spain": "Gründer und Redakteur, lebt in Spanien",
    "Dmytro shapes each edition himself: he checks every AI-written summary against the original reporting and cuts anything that falls short.": "Dmytro stellt jede Ausgabe selbst zusammen: Er vergleicht jede KI-Zusammenfassung mit dem Originalbericht und streicht, was nicht gut genug ist.",
    "Meet the editor": "Mehr über Dmytro",
    "editions": {"one": "Ausgabe", "other": "Ausgaben"},
    "since {date}": "seit dem {date}",
    "News by topic": "Nachrichten nach Thema",
    "Latest news by topic": "Aktuelle Nachrichten nach Thema",
    "Interactive tools and quizzes": "Rechner und Quizze",
    "More from Spanified": "Mehr von Spanified",
    "Practical calculators, quick quizzes and guides for life in Spain. Free, no sign-up.": "Praktische Rechner, kurze Quizze und Ratgeber für das Leben in Spanien. Kostenlos und ohne Anmeldung.",
    "Calculators for life in Spain": "Rechner für das Leben in Spanien",
    "Taxes, property and bills worked out in plain English.": "Steuern, Immobilien und Strom, verständlich vorgerechnet.",
    "Open calculator": "Zum Rechner",
    "Quizzes, two minutes each": "Quizze für zwei Minuten",
    "{title} quiz cover": "Titelbild zum Quiz „{title}“",
    "Take the quiz": "Quiz starten",
    "Latest articles": "Neue Ratgeber",
    "Practical guides to living in Spain — learned by doing, written in plain English.": "Praktisches für den Alltag in Spanien, aus eigener Erfahrung und verständlich erklärt.",
    "Read the article": "Weiterlesen",
    "All articles": "Alle Ratgeber",
    "Questions": "Fragen",
    "Questions, answered": "Fragen und Antworten",
    "The short version of what readers ask us most. Anything else?": "Die wichtigsten Fragen, kurz beantwortet. Ist noch etwas offen?",
    "Write to us": "Schreib uns",
    "Subscribe": "Abonnieren",
    "Start tomorrow morning with Spain Daily": "„Spanien am Morgen“ ab morgen in deinem Postfach",
    "Join 1,000+ email subscribers. Free, one email a day, cancel anytime.": "Kostenlos, eine E-Mail am Tag, jederzeit abbestellbar.",

    # Latest-edition preview on /de/subscribe
    # (partials/latest-edition-preview.html).
    "The latest edition, as it arrived in readers' inboxes": "So sieht die neueste Ausgabe aus",
    "And {n} more stories.": {"one": "Und {n} weitere Meldung.", "other": "Und {n} weitere Meldungen."},
    "Read this edition in full": "Ganze Ausgabe lesen",

    # Site header (partials/header.html)
    "Spanified home": "Spanified: zur Startseite",
    "Spain news in plain English": "Spanien-News auf Deutsch",
    "Show menu": "Menü öffnen",
    "Hide menu": "Menü schließen",
    "Calculators": "Rechner",
    "Quizzes": "Quizze",
    "Real or AI? — Spain news": "Echt oder KI? Spanien-News",
    "Real Law or Myth? — Spanish law": "Echt oder erfunden? Spanische Gesetze",
    "About": "Über uns",
    "Contact": "Kontakt",

    # Shared partials: breadcrumbs, language switcher, feed link, subscribe form, cookie banner.
    "Breadcrumb": "Navigationspfad",
    "Editor": "Redakteur",
    "Confirm": "Bestätigen",
    "Success": "Bestätigt",
    "Unsubscribe": "Abmelden",
    "Language": "Sprache",
    "Email address": "E-Mail-Adresse",
    "you@example.com": "du@example.com",
    "I agree to receive Spain Daily and accept the <a href=\"{privacy}\">data privacy statement</a> and <a href=\"{terms}\">Terms of Use</a>.": "Ich möchte „Spanien am Morgen“ per E-Mail bekommen und akzeptiere die <a href=\"{privacy}\">Datenschutzerklärung</a> und die <a href=\"{terms}\">Nutzungsbedingungen</a>.",
    "Leave this field empty": "Dieses Feld bitte leer lassen",
    "Cookie choice": "Cookie-Auswahl",
    "We’d like to use cookies for analytics and ad measurement, ours and our partners’.": "Für Statistik und Werbemessung würden wir gern Cookies nutzen, eigene und die unserer Partner.",
    "Cookie policy": "Cookie-Richtlinie",
    "<strong>Necessary</strong> — always on: calculator and quiz state, your cookie choice, bot check on forms.": "<strong>Notwendig</strong>: immer an. Stand von Rechnern und Quizzen, deine Cookie-Auswahl, Bot-Prüfung in Formularen.",
    "<strong>Analytics</strong> — Google Analytics counts visits and popular pages.": "<strong>Statistik</strong>: Google Analytics zählt Besuche und beliebte Seiten.",
    "<strong>Marketing</strong> — Meta Pixel measures sign-ups from our Facebook and Instagram ads.": "<strong>Marketing</strong>: Das Meta-Pixel misst Anmeldungen über unsere Anzeigen auf Facebook und Instagram.",
    "Reject": "Ablehnen",
    "Accept": "Akzeptieren",
    "Settings": "Einstellungen",
    "Save choices": "Auswahl speichern",

    # OG image cards (og_images.py).
    "SPAIN DAILY": "SPANIEN AM MORGEN",
    "GUIDE": "RATGEBER",
    "CALCULATOR": "RECHNER",
    "5-minute read": "5 Minuten Lesezeit",
    "{n}-minute read": {"one": "{n} Minute Lesezeit", "other": "{n} Minuten Lesezeit"},
    "Every morning": "Jeden Morgen",
    "Spain's top news, in English.": "Das Wichtigste aus Spanien, auf Deutsch.",

    # --- Quizzes ---
    # Home page quiz block
    "Real stories from Spain, mixed with inventions. Can you tell which is which?": "Echte Geschichten aus Spanien und frei erfundene, bunt gemischt. Rate mit.",
    "Take the quiz: {title}": "Quiz starten: {title}",
    # Quiz pages (quiz.html, quiz-result.html, quiz-success.html, quiz-subscribed.html)
    "Quiz": "Quiz",
    "Spanified quiz": "Spanified-Quiz",
    "Some of these really happened in Spain. The rest we made up. Can you guess which is which?": "Manches davon ist in Spanien wirklich passiert, den Rest haben wir erfunden. Erkennst du, was stimmt?",
    "Try the first one. Real or fake?": "Fang gleich an: echt oder fake?",
    "Start the quiz": "Quiz starten",
    "2 minutes · 10 questions · no email needed to play": "2 Minuten · 10 Fragen · ohne E-Mail-Adresse",
    "Your answers": "Deine Antworten",
    "Your persona is sealed": "Dein Typ ist noch geheim",
    "Open it with your email": "Mit deiner E-Mail-Adresse aufdecken",
    "Confirm the link we send you and your persona opens right away. You also get Spain's top news in English every morning, free.": "Klick auf den Link in unserer E-Mail, und dein Typ wird sofort aufgedeckt. Dazu bekommst du jeden Morgen kostenlos das Wichtigste aus Spanien auf Deutsch.",
    "Reveal my persona": "Meinen Typ aufdecken",
    "{n} daily editions · free · unsubscribe anytime": {"one": "{n} Ausgabe bisher · kostenlos · jederzeit abbestellbar", "other": "{n} Ausgaben bisher · kostenlos · jederzeit abbestellbar"},
    "No thanks, just show my result": "Nein danke, nur mein Ergebnis zeigen",
    "Your persona": "Dein Typ",
    "Think a friend would score higher? Send it.": "Wer schafft mehr? Schick das Quiz weiter.",
    "Spain's news, in plain English": "Spanien-News auf Deutsch",
    "One sharp email every morning. Free, unsubscribe anytime.": "Jeden Morgen eine E-Mail, kurz und klar. Kostenlos, jederzeit abbestellbar.",
    "↺ Retake the quiz": "↺ Quiz wiederholen",
    "Try the other quiz: {title}": "Probier das andere Quiz: {title}",
    "Try the other quiz": "Probier das andere Quiz",
    "Play now →": "Jetzt spielen →",
    "Take the quiz yourself": "Mach das Quiz selbst",
    "Share your result": "Teile dein Ergebnis",
    "Your friend scored <strong>{score}/10</strong> — {title}": "Hier hat jemand <strong>{score}/10</strong> geschafft: {title}",
    "{result} — {quiz} — Spanified": "{result} | {quiz}",
    "{result} — {quiz}": "{result} | {quiz}",
    "Can you beat {score}/10? Take the quiz": "Schaffst du mehr als {score}/10? Quiz starten",
    "Subscribed — your quiz result — Spanified": "Angemeldet: dein Quiz-Ergebnis | Spanified",
    "You're subscribed — see your {title} quiz result.": "Du bist angemeldet. Hier ist dein Ergebnis im Quiz „{title}“.",
    "Email confirmed. Spain Daily arrives tomorrow morning.": "E-Mail bestätigt. „Spanien am Morgen“ kommt morgen früh.",
    "{title} quiz result": "Ergebnis im Quiz „{title}“",
    "Can't wait until tomorrow?": "Du willst nicht bis morgen warten?",
    "Read the latest digest": "Neueste Ausgabe lesen",
    "Your result is on another device": "Dein Ergebnis liegt auf einem anderen Gerät",
    "Your result lives on the device and browser where you took the quiz. Open this page from there, or retake the quiz here. It takes 2 minutes and needs no email.": "Dein Ergebnis ist auf dem Gerät und in dem Browser gespeichert, in dem du das Quiz gemacht hast. Öffne diese Seite dort oder wiederhole das Quiz hier. Das dauert 2 Minuten und geht ohne E-Mail.",
    "Retake the quiz": "Quiz wiederholen",
    "Quiz signup received — Spanified": "Anmeldung über das Quiz eingegangen | Spanified",
    "Quiz signup received. Confirm your email to reveal your result.": "Deine Anmeldung ist da. Bestätige deine E-Mail-Adresse, um dein Ergebnis zu sehen.",
    "Check your inbox": "Schau in dein Postfach",
    "One click left": "Nur noch ein Klick",
    "You're subscribing to <strong>Spain Daily</strong> — one free email every morning. Click the confirmation link in your email — your quiz result will open right after.": "Du abonnierst <strong>„Spanien am Morgen“</strong>, jeden Morgen eine kostenlose E-Mail. Klick auf den Bestätigungslink in der E-Mail, dann öffnet sich gleich dein Quiz-Ergebnis.",
    "<strong>Open the email</strong> from Spain Daily (arrives within a minute)": "<strong>Öffne die E-Mail</strong> von „Spanien am Morgen“ (sie kommt innerhalb einer Minute)",
    "<strong>Click the confirmation link</strong> inside": "<strong>Klick auf den Bestätigungslink</strong> in der E-Mail",
    "<strong>Your quiz result opens</strong> — persona, score breakdown and shareable badge": "<strong>Dein Quiz-Ergebnis öffnet sich</strong>: dein Typ, deine Punkte und ein Bild zum Teilen",
    "Until you click that link, you're <strong>not</strong> subscribed yet — your result stays locked.": "Solange du den Link nicht angeklickt hast, bist du <strong>noch nicht</strong> angemeldet, und dein Ergebnis bleibt verdeckt.",
    "Can't find the email?": "Keine E-Mail da?",
    "Check your <strong>Spam</strong> and <strong>Promotions</strong> tabs — it often lands there.": "Schau im <strong>Spam-Ordner</strong> und unter <strong>Werbung</strong> nach. Dort landet sie oft.",
    "If you find it, mark it as <strong>not spam</strong> or move it to your inbox.": "Wenn du sie dort findest, markiere sie als <strong>„Kein Spam“</strong> oder verschieb sie in den Posteingang.",
    "Wrong address?": "Bei der Adresse vertippt?",
    "{title} — Spanified": "{title}",
    "{title} — 10 questions, 2 minutes, half of it really happened in Spain. Take the quiz:": "{title} 10 Fragen, 2 Minuten, und die Hälfte ist in Spanien wirklich passiert. Mach das Quiz:",

    # --- Calculators ---
    # Breadcrumbs of the amount pages
    "{amount} per month": "{amount} im Monat",
    "Take home {amount} a month": "{amount} netto im Monat",
    # OG cards (CALCULATOR_OG and the amount pages)
    "IRPF, Social Security & Renta, by region": "IRPF, Sozialabgaben und Renta nach Region",
    "Cuota, IRPF & take-home pay, by region": "Beitrag, IRPF und Netto nach Region",
    "ITP, IVA/IGIC & AJD, by region": "ITP, IVA/IGIC und AJD nach Region",
    "Net yield after costs & tax": "Nettomietrendite nach Kosten und Steuern",
    "PVPC vs fixed-price tariffs": "PVPC und Festpreistarife",
    "{net} net a year  •  {rate} effective rate": "{net} netto im Jahr  •  {rate} Abzüge",
    "Cuota {quota} a month  •  {rate} total burden": "Beitrag {quota} im Monat  •  {rate} Abzüge",
    "{gross} gross  •  {net} net yield": "{gross} brutto  •  {net} netto",
    # Breadcrumbs and share texts (render_calculators)
    "Net Salary": "Nettogehalt",
    "Autónomo Tax": "Autónomo-Steuern",
    "Property Buying Cost": "Kaufnebenkosten",
    "Rental Yield": "Mietrendite",
    "Electricity Bill": "Stromrechnung",
    "Spain Net Salary Calculator — payslip, IRPF and Renta refund by region — Spanified": "Brutto-Netto-Rechner Spanien: Gehalt, IRPF und Erstattung nach Region | Spanified",
    "Autónomo Tax Calculator — Spain self-employed taxes — Spanified": "Autónomo-Rechner: Steuern für Selbstständige in Spanien | Spanified",
    "Spain Property Buying Cost Calculator — ITP, IVA/IGIC & AJD by region — Spanified": "Kaufnebenkosten-Rechner Spanien: ITP, IVA/IGIC und AJD nach Region | Spanified",
    "Spain Rental Yield Calculator — net yield after tax — Spanified": "Mietrendite-Rechner Spanien: Nettomietrendite nach Steuern | Spanified",
    "Spain Electricity Bill Calculator — PVPC & Tariff Comparison — Spanified": "Stromrechner Spanien: PVPC und Tarife im Vergleich | Spanified",
    # Shared by the calculator templates
    "Frequently Asked Questions": "Häufige Fragen",
    "More Spain calculators": "Weitere Rechner für Spanien",
    " — your payslip after IRPF and Social Security, the Renta refund and every region compared.": " – dein Gehalt nach IRPF und Sozialabgaben, die Erstattung mit der Renta und alle Regionen im Vergleich.",
    " — social security quota and IRPF if you are self-employed.": " – Autónomo-Beitrag und IRPF, wenn du selbstständig bist.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region, before you buy.": " – ITP, IVA oder IGIC, AJD, Notar und Grundbuch nach Region, bevor du kaufst.",
    " — net yield, cash-on-cash and IRR of a Spanish rental, with resident and non-resident taxes.": " – Nettomietrendite, Cash-on-Cash und IRR einer Mietwohnung in Spanien, mit Steuern für Residenten und Nichtresidenten.",
    "Calculation Error:": "Fehler bei der Berechnung:",
    "Please check your inputs or contact support if the problem persists.": "Prüf deine Eingaben. Wenn der Fehler bleibt, schreib uns.",
    # calculator-electricity.html
    "Spain Electricity Bill Calculator": "Stromrechner für Spanien",
    "Monthly electricity bill + supplier comparison — contracted power, kWh, taxes and VAT, in English.": "Schätze deine monatliche Stromrechnung in Spanien aus Leistung, kWh, Steuern und IVA und vergleiche die Tarife verschiedener Anbieter.",
    "Consumption": "Verbrauch",
    "Billing period": "Abrechnungszeitraum",
    "Length of the bill you are modelling. Most Spanish bills cover 30 days (some meters bill bimonthly — use 60 then).": "Wie viele Tage die Rechnung umfasst. Meist sind es in Spanien 30. Bei manchen Zählern kommt sie alle zwei Monate, dann nimm 60.",
    "days ·": "Tage ·",
    "Contracted power": "Leistung",
    "Your contracted capacity in kW (potencia contratada). You pay the capacity charge for it every day — see the supplier cards for the €/kW/day rate. Typical flats: 3.45–5.75 kW.": "Deine vertraglich vereinbarte Leistung in kW (potencia contratada). Den Leistungspreis dafür zahlst du jeden Tag, den Satz in €/kW/Tag findest du bei den Anbietern. Typisch für Wohnungen: 3,45–5,75\u00a0kW.",
    "Total kWh used during the billing period on a flat (fv) tariff. Check the number on your bill — it is the 'energía consumida' figure.": "Alle kWh, die du im Abrechnungszeitraum mit einem Einheitstarif verbraucht hast. Auf der Rechnung steht die Zahl unter „energía consumida“.",
    "kWh / period ·": "kWh / Zeitraum ·",
    "kW ·": "kW ·",
    "kWh ·": "kWh ·",
    "kWh": "kWh",
    "Subtotal": "Zwischensumme",
    "Total": "Summe",
    "Punta (peak)": "Hochtarif (punta)",
    "kWh consumed during peak hours (typically weekdays 10:00–14:00 and 18:00–22:00). The most expensive period on time-of-use tariffs.": "Verbrauch in den Spitzenstunden (meist werktags 10:00–14:00 und 18:00–22:00 Uhr). Die teuerste Zeit bei Tarifen nach Uhrzeit.",
    "Llano (shoulder)": "Mitteltarif (llano)",
    "kWh consumed during shoulder hours — usually early morning and midday, priced between punta and valle.": "Verbrauch in den Stunden dazwischen, meist früh am Morgen und mittags. Der Preis liegt zwischen punta und valle.",
    "Valle (off-peak)": "Niedertarif (valle)",
    "kWh consumed during off-peak hours — nights and weekends. The cheapest period; shift laundry, dishwasher and EV charging here.": "Verbrauch nachts und am Wochenende. Die günstigste Zeit, gut für Waschmaschine, Spülmaschine und E-Auto.",
    "Total consumption:": "Gesamtverbrauch:",
    "Lowest estimated bill": "Günstigste Rechnung",
    "Suppliers": "Anbieter",
    "+ Add supplier (up to 5)": "+ Anbieter hinzufügen (bis zu 5)",
    "Default rates are illustrative figures based on typical Spanish market offers — always check the current tariff sheet (hoja de información) before switching supplier.": "Die voreingestellten Preise sind Richtwerte nach typischen Angeboten in Spanien. Sieh vor einem Wechsel immer im aktuellen Tarifblatt (hoja de información) nach.",
    "Supplier comparison": "Anbieter im Vergleich",
    "Supplier": "Anbieter",
    "Power": "Leistung",
    "Energy": "Verbrauch",
    "Tax (5.11%)": "Steuer (5,11\u00a0%)",
    "VAT": "IVA",
    "Saving": "Ersparnis",
    "Bill breakdown": "Rechnung im Detail",
    "Results are estimates for educational purposes. Regulated charges (electricity tax, network access, metering) change over time and your actual bill may differ.": "Die Ergebnisse sind Schätzungen zur Orientierung. Regulierte Posten (Stromsteuer, Netzentgelte, Zähler) ändern sich, deine echte Rechnung kann abweichen.",
    "Paying too much for electricity? Share this calculator.": "Kennst du jemanden, der zu viel für Strom zahlt? Teile diesen Rechner.",
    # "More Spain calculators" lists (the English keys start with " — ")
    " — ITP, IVA, AJD, notary and registry fees by region.": " – ITP, IVA, AJD, Notar und Grundbuch nach Region.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region.": " – ITP, IVA oder IGIC, AJD, Notar und Grundbuch nach Region.",
    " — compare with a payslip: IRPF, Social Security and the Renta refund.": " – zum Vergleich mit einem Angestelltengehalt: IRPF, Sozialabgaben und Erstattung mit der Renta.",
    " — compare your salary with working as self-employed: quota and IRPF.": " – vergleiche dein Gehalt mit der Selbstständigkeit: Autónomo-Beitrag und IRPF.",
    " — estimate the monthly bill and compare tariffs, useful for the running costs of a rental.": " – schätze die Stromrechnung und vergleiche Tarife, praktisch für die laufenden Kosten einer Mietwohnung.",
    " — estimate the monthly bill and compare tariffs.": " – schätze die Stromrechnung und vergleiche Tarife.",
    " — estimate your monthly bill and compare tariffs.": " – schätze deine Stromrechnung und vergleiche Tarife.",
    " — net yield, cash flow and IRR of a rental flat after tax.": " – Nettomietrendite, Cashflow und IRR einer Mietwohnung nach Steuern.",
    " — quota and IRPF if you are self-employed.": " – Autónomo-Beitrag und IRPF, wenn du selbstständig bist.",
    " — social security quota and IRPF if you are self-employed, or run your lets as a business.": " – Autónomo-Beitrag und IRPF, wenn du selbstständig bist oder gewerblich vermietest.",
    " — what changes if you go freelance: Social Security brackets, form 130, IVA and deductions.": " – was sich ändert, wenn du dich selbstständig machst: Beitragsstufen, Formular 130, IVA und Abzüge.",
    " — your own region, age, family and months as autónomo.": " – mit deiner Region, deinem Alter, deiner Familie und deiner Zeit als Autónomo.",
    " — your own region, family, flexible pay and the Beckham law.": " – mit deiner Region, deiner Familie, Gehaltsextras und Beckham-Gesetz.",
    " — your own rent, mortgage, tax status, cash-on-cash and IRR.": " – mit deiner Miete, deiner Hypothek und deinem Steuerstatus, dazu Cash-on-Cash und IRR.",
    " — your payslip after IRPF and Social Security, every region compared.": " – dein Gehalt nach IRPF und Sozialabgaben, alle Regionen im Vergleich.",
    "Autónomo taxes in Spain: the complete guide": "Steuern für Autónomos in Spanien: der komplette Ratgeber",
    # Region names (the <option> labels; build.py parses the English ones)
    "Andalusia": "Andalusien",
    "Aragon": "Aragonien",
    "Asturias": "Asturien",
    "Balearic Islands": "Balearen",
    "Basque Country": "Baskenland",
    "Canary Islands": "Kanaren",
    "Cantabria": "Kantabrien",
    "Castilla and Leon": "Kastilien und León",
    "Castilla-La Mancha": "Kastilien-La Mancha",
    "Catalonia": "Katalonien",
    "Ceuta": "Ceuta",
    "Extremadura": "Extremadura",
    "Galicia": "Galicien",
    "La Rioja": "La Rioja",
    "Madrid": "Madrid",
    "Melilla": "Melilla",
    "Murcia": "Murcia",
    "Navarre": "Navarra",
    "Valencian Community": "Region Valencia",
    # Shared calculator UI
    "Item": "Posten",
    "Amount": "Betrag",
    "Per month": "Im Monat",
    "Per year": "Im Jahr",
    "Region": "Region",
    "Parameters": "Deine Angaben",
    "Property type": "Art der Immobilie",
    "Reset to defaults": "Zurücksetzen",
    "Personalise this calculation": "Mit deinen Zahlen rechnen",
    "Personalise it in the Spain salary calculator": "Mit deinen Zahlen rechnen",
    "Spain Salary Calculator": "Brutto-Netto-Rechner Spanien",
    "Versus Madrid": "Abstand zu Madrid",
    "reference": "Referenz",
    "Lower": "Weniger",
    "Higher": "Mehr",
    "Lower price": "Günstiger",
    "Higher price": "Teurer",
    "Net a month": "Netto im Monat",
    "Net a year": "Netto im Jahr",
    "month": "Monat",
    "months": "Monate",
    "years": "Jahre",
    "yr": "Jahr",
    "a month": "im Monat",
    "a year": "im Jahr",
    "{amount} a month": "{amount} im Monat",
    "€/mo": "€/Monat",
    "€/yr": "€/Jahr",
    "%/yr": "%/Jahr",
    "€ / yr ·": "€ / Jahr ·",
    "% of price": "% vom Preis",
    "% of rent": "% der Miete",
    # Link grids (partials/*-links.html, *_links())
    "Net salary for other common wages": "Nettogehalt für andere Jahresgehälter",
    "Net salary by monthly wage": "Nettogehalt nach Monatsgehalt",
    "{amount} gross to net in Spain": "{amount} brutto in netto in Spanien",
    "{amount} gross per month to net in Spain": "{amount} brutto im Monat in netto",
    "Autónomo net pay by annual net revenue": "Was Autónomos je nach Gewinn bleibt",
    "What an autónomo must earn to take home...": "Nötiger Gewinn für dein Wunschnetto",
    "Autónomo net pay on {amount} a year in Spain": "{amount} Gewinn im Jahr als Autónomo",
    "What an autónomo must earn to take home {amount} a month": "{amount} netto im Monat als Autónomo",
    "Rental yield by purchase price": "Mietrendite nach Kaufpreis",
    "Rental yield on a {amount} property in Spain": "Mietrendite einer Wohnung für {amount}",
    # calculator-net-salary.html
    "Spain Net Salary Calculator": "Brutto-Netto-Rechner Spanien",
    "Your payslip after Social Security and IRPF, what the Renta will refund or charge, and how your take-home pay compares across every region, including the foral Navarre and Basque Country.": "Dein Gehalt nach Sozialabgaben und Einkommensteuer (IRPF), die Erstattung oder Nachzahlung mit der Steuererklärung (Renta) und dein Netto in allen Regionen, auch in Navarra und im Baskenland mit ihrem eigenen Steuersystem.",
    "Calculator views": "Ansichten des Rechners",
    "Tax brackets by region": "Steuerstufen nach Region",
    "Jump to your payslip ↓": "Zu deiner Gehaltsabrechnung ↓",
    "Salary": "Gehalt",
    "I know my": "Ich starte mit",
    "Gross salary": "Bruttogehalt",
    "Target net pay": "Wunschnetto",
    "Gross: work out your net pay. Target net: work out the gross salary you need to take home that amount.": "Bruttogehalt: Der Rechner zeigt dein Netto. Wunschnetto: Der Rechner zeigt, wie viel Brutto du dafür brauchst.",
    "Amount per": "Betrag pro",
    "Adjust the amount": "Betrag einstellen",
    "Payslips a year": "Gehälter im Jahr",
    "14 prorated": "14 umgelegt",
    "14: two extra payslips, usually in June and December. Prorated: the two extras are spread over 12 equal payslips. Your yearly total is the same.": "14: zwei Extragehälter, meist im Juni und im Dezember. Umgelegt: Die beiden Extragehälter verteilen sich auf 12 gleiche Gehälter. Im Jahr kommt dasselbe heraus.",
    "Where you live": "Wo du wohnst",
    "Your tax residence is the region where you spent the most days of the year; it sets the regional half of IRPF. Ceuta and Melilla residents pay 40% of the IRPF.": "Steuerlich zählt die Region, in der du die meisten Tage des Jahres verbracht hast. Von ihr hängt die regionale Hälfte der IRPF ab. Wer in Ceuta oder Melilla wohnt, zahlt 40\u00a0% der IRPF.",
    "Payslip withholding uses one national table, so it is the same in every region; the regional difference shows up at the Renta. The Basque Country and Navarre are different: they run their own (foral) IRPF and withholding tables, and the Beckham law does not apply there.": "Der IRPF-Einbehalt vom Gehalt läuft nach einer landesweiten Tabelle und ist in jeder Region gleich. Der Unterschied zwischen den Regionen zeigt sich erst mit der Renta. Ausnahmen sind das Baskenland und Navarra: Sie haben eine eigene IRPF und eigene Tabellen (régimen foral), und das Beckham-Gesetz gilt dort nicht.",
    "Tax regime": "Besteuerung",
    "Standard": "Normal",
    "Beckham law": "Beckham-Gesetz",
    "Beckham law: special regime for people who moved to Spain for work (art. 93 LIRPF). 24% flat up to €600,000, 47% above, no deductions. Region and family do not change the tax. Not available in Navarre or the Basque Country.": "Beckham-Gesetz: Sonderregelung für alle, die für die Arbeit nach Spanien gezogen sind (Art.\u00a093 LIRPF). Pauschal 24\u00a0% bis 600.000\u00a0€, darüber 47\u00a0%, ohne Abzüge. Region und Familie ändern die Steuer nicht. Gilt nicht in Navarra und im Baskenland.",
    "About you": "Über dich",
    "Age": "Alter",
    "Under 65": "Unter 65",
    "From 65 your personal minimum rises by €1,150, and by €1,400 more from 75.": "Ab 65 steigt dein persönlicher Freibetrag um 1.150\u00a0€, ab 75 um weitere 1.400\u00a0€.",
    "Contract": "Vertrag",
    "Permanent": "Unbefristet",
    "Temporary (under 1 year)": "Befristet (unter 1 Jahr)",
    "Temporary contracts pay 1.60% unemployment contribution instead of 1.55%, and contracts under a year have a 2% minimum withholding.": "Bei befristeten Verträgen sind es 1,60\u00a0% statt 1,55\u00a0% für die Arbeitslosenversicherung. Läuft der Vertrag kürzer als ein Jahr, werden mindestens 2\u00a0% IRPF einbehalten.",
    "Your disability": "Deine Behinderung",
    "Officially recognised degree. It raises your minimum and your deductible expenses. \"With help\" means you need assistance from others or have reduced mobility.": "Der amtlich anerkannte Grad. Er erhöht deinen Freibetrag und deine abziehbaren Ausgaben. „Mit Hilfe“ heißt, dass du auf andere angewiesen oder in deiner Mobilität eingeschränkt bist.",
    "None or under 33%": "Keine oder unter 33\u00a0%",
    "33% to 64%": "33\u00a0% bis 64\u00a0%",
    "33% to 64%, with help or reduced mobility": "33\u00a0% bis 64\u00a0%, mit Hilfe oder eingeschränkter Mobilität",
    "65% or more": "Ab 65\u00a0%",
    "Joint tax return": "Gemeinsame Veranlagung",
    "Joint return (tributación conjunta): €3,400 off the base for a married couple, assumed here with a spouse without income; €2,150 for a single parent living with their children. On the payslip this only changes the income below which nothing is withheld, so above about €17,000 the withholding stays the same and the saving comes at the Renta. Basque Country: 4,896 € off the base for any family unit. Navarre: your spouse’s own personal minimum (2,364 €) or +668 € for a single parent, taken off the tax.": "Gemeinsame Steuererklärung (tributación conjunta): 3.400\u00a0€ weniger Bemessungsgrundlage für Ehepaare, hier mit einem Partner ohne Einkommen, und 2.150\u00a0€ für Alleinerziehende, die mit ihren Kindern leben. Auf der Gehaltsabrechnung ändert sich dadurch nur die Grenze, bis zu der nichts einbehalten wird. Ab etwa 17.000\u00a0€ bleibt der Einbehalt also gleich, und die Ersparnis kommt mit der Renta. Baskenland: 4.896\u00a0€ weniger Bemessungsgrundlage für jede Familie. Navarra: der persönliche Freibetrag des Partners (2.364\u00a0€) oder 668\u00a0€ mehr für Alleinerziehende, direkt von der Steuer abgezogen.",
    "No, individual return": "Nein, jeder für sich",
    "Married, spouse without income": "Verheiratet, Partner ohne Einkommen",
    "Single parent with children": "Alleinerziehend mit Kindern",
    "Moved town for this job": "Für diesen Job umgezogen",
    "Geographic mobility: if you accepted a job that made you move your home to another municipality, you deduct €2,000 more in the year of the move and the next one.": "Wenn du für einen Job in eine andere Gemeinde gezogen bist (movilidad geográfica), ziehst du im Jahr des Umzugs und im Jahr danach 2.000\u00a0€ mehr ab.",
    "Family": "Familie",
    "Children under 3": "Kinder unter 3",
    "Children (and adopted or fostered children) under 3 who live with you. Each adds an extra €2,800 to the minimum.": "Kinder unter 3, die bei dir leben, auch Adoptiv- und Pflegekinder. Für jedes steigt der Freibetrag um weitere 2.800\u00a0€.",
    "Children 3–24": "Kinder 3–24",
    "Children aged 3 to 24 who live with you and earn under €8,000 a year. Disabled children count at any age.": "Kinder von 3 bis 24, die bei dir leben und weniger als 8.000\u00a0€ im Jahr verdienen. Kinder mit Behinderung zählen in jedem Alter.",
    "Shared with the other parent": "Mit dem anderen Elternteil geteilt",
    "Each parent applies half of the child minimum when both are entitled to it, e.g. with shared custody or separate tax returns.": "Jeder Elternteil setzt die Hälfte des Kinderfreibetrags an, wenn er beiden zusteht, z. B. bei geteiltem Sorgerecht oder getrennten Steuererklärungen.",
    "Children with a disability": "Kinder mit Behinderung",
    "Add a child with an officially recognised disability. They must also be counted above.": "Füge ein Kind mit amtlich anerkannter Behinderung hinzu. Es muss oben schon mitgezählt sein.",
    "Add child": "Kind hinzufügen",
    "Parents 65–74": "Eltern 65–74",
    "Parents or grandparents aged 65 to 74 who live with you at least half the year and earn under €8,000.": "Eltern oder Großeltern von 65 bis 74, die mindestens das halbe Jahr bei dir leben und weniger als 8.000\u00a0€ verdienen.",
    "Parents 75+": "Eltern ab 75",
    "Parents or grandparents aged 75 or older who live with you. Each adds €1,400 on top.": "Eltern oder Großeltern ab 75, die bei dir leben. Für jeden kommen 1.400\u00a0€ dazu.",
    "Parents with a disability": "Eltern mit Behinderung",
    "Add a parent or grandparent with an officially recognised disability who lives with you. Count them above if 65 or older; a younger one is counted automatically.": "Füge einen Elternteil oder Großelternteil mit amtlich anerkannter Behinderung hinzu, der bei dir lebt. Ab 65 zählst du die Person auch oben mit, jüngere werden automatisch gezählt.",
    "Add parent": "Elternteil hinzufügen",
    "Flexible pay": "Gehaltsextras",
    "Benefits paid instead of salary are free of IRPF up to a limit, but still pay Social Security.": "Extras anstelle von Gehalt sind bis zu einer Grenze frei von IRPF. Sozialabgaben fallen trotzdem an.",
    "Health insurance": "Kranken\u00adversicherung",
    "Private health insurance through your employer. Tax-free up to €500 per insured person (€1,500 if disabled).": "Private Krankenversicherung über den Arbeitgeber. Steuerfrei bis 500\u00a0€ pro versicherter Person (1.500\u00a0€ bei Behinderung).",
    "People": "Personen",
    "Insured people: you, your spouse and children. €500 each is tax-free.": "Versicherte: du, dein Partner und deine Kinder. Pro Person sind 500\u00a0€ steuerfrei.",
    "{label}: how it is paid": "{label}: wie es bezahlt wird",
    "From my salary": "Vom Gehalt",
    "On top of salary": "Zusätzlich",
    "Meal card": "Essenskarte",
    "Ticket or card for meals on working days. Tax-free up to €11 a day (about €2,420 a year).": "Gutschein oder Karte für Mahlzeiten an Arbeitstagen. Steuerfrei bis 11\u00a0€ am Tag (rund 2.420\u00a0€ im Jahr).",
    "Public transport": "Nahverkehr",
    "Transport card for commuting. Tax-free up to €1,500 a year.": "Karte für den Arbeitsweg. Steuerfrei bis 1.500\u00a0€ im Jahr.",
    "Nursery": "Kita",
    "Nursery school fees for children under 3, paid to the school. Fully tax-free.": "Kita-Gebühren für Kinder unter 3, direkt an die Kita gezahlt. Vollständig steuerfrei.",
    "Pension and more": "Pensionsplan und mehr",
    "Your pension plan": "Dein Pensionsplan",
    "What you pay into a pension plan. It reduces your taxable base by up to €1,500, or more through a company plan.": "Was du in einen Pensionsplan einzahlst. Das senkt deine Bemessungsgrundlage um bis zu 1.500\u00a0€, über einen Firmenplan auch um mehr.",
    "Employer pension": "Firmen-Pensions\u00adplan",
    "What your employer pays into your company pension plan. It is taxable pay, but you deduct it again, up to €8,500.": "Was dein Arbeitgeber in deinen Firmen-Pensionsplan einzahlt. Es zählt als Einkommen, aber du ziehst es wieder ab, bis zu 8.500\u00a0€.",
    "Hours a week": "Stunden pro Woche",
    "Used for your net hourly pay (hours × 52 weeks).": "Für dein Netto pro Stunde (Stunden × 52 Wochen).",
    "Accident insurance": "Unfall\u00adversicherung",
    "Workplace accident premium (AT/EP) your employer pays. It depends on the activity: about 1.5% for offices, up to 7% for construction.": "Beitrag zur Arbeitsunfallversicherung (AT/EP), den dein Arbeitgeber zahlt. Er hängt von der Tätigkeit ab: rund 1,5\u00a0% im Büro, bis 7\u00a0% auf dem Bau.",
    "Your monthly payslip": "Deine Gehaltsabrechnung",
    "Monthly payslip breakdown": "Gehaltsabrechnung im Detail",
    "You keep": "Dir bleiben",
    "At the Renta": "Mit der Renta",
    "Payslip withholding vs the tax you really owe": "IRPF-Einbehalt und tatsächliche Steuer",
    "Where your employer's money goes": "Wohin das Geld deines Arbeitgebers geht",
    "How it's calculated": "So wird gerechnet",
    "Social Security": "Sozialabgaben",
    "Annual IRPF (your Renta)": "IRPF im Jahr (deine Renta)",
    "Tax brackets": "Steuerstufen",
    "Combine state and regional": "Staat und Region zusammen",
    "Tax brackets, scrolls horizontally": "Steuerstufen, seitlich scrollbar",
    "Payslip withholding": "IRPF-Einbehalt",
    "Employer cost": "Kosten für den Arbeitgeber",
    "The same salary in every region": "Dasselbe Gehalt in jeder Region",
    "Net pay by region, scrolls horizontally": "Netto nach Region, seitlich scrollbar",
    "Difference": "Unterschied",
    "IRPF brackets, scrolls horizontally": "IRPF-Stufen, seitlich scrollbar",
    "Taxable base": "Bemessungsgrundlage",
    "State": "Staat",
    "h": "h",
    "Regional": "Region",
    "Every region at a glance": "Alle Regionen auf einen Blick",
    "Combined state and regional rate on the first euro, at 30,000 €, at 60,000 € and at the top. Click a region to see its full scale.": "Steuersatz von Staat und Region zusammen: auf den ersten Euro, bei 30.000\u00a0€, bei 60.000\u00a0€ und ganz oben. Klick auf eine Region, um alle Stufen zu sehen.",
    "Rates by region, scrolls horizontally": "Steuersätze nach Region, seitlich scrollbar",
    "First €": "Erster €",
    "30,000 €": "30.000\u00a0€",
    "60,000 €": "60.000\u00a0€",
    "Top": "Höchstsatz",
    "Top from": "Höchstsatz ab",
    "Share your calculation: the link keeps every setting.": "Teile deine Rechnung: Im Link sind alle Angaben gespeichert.",
    # calculator-net-salary-amount.html
    "Net a month, 12 payments": "Netto im Monat, 12 Gehälter",
    "{amount} on the payslip": "{amount} laut Abrechnung",
    "Net a month, 14 payments": "Netto im Monat, 14 Gehälter",
    "plus 2 extra payslips of {amount}": "plus 2 Extragehälter von {amount}",
    "from {amount} gross": "von {amount} brutto",
    "From {amount} gross to net": "Von {amount} brutto zum Netto",
    "Employee Social Security (6.5%)": "Sozialversicherungsbeiträge (6,5\u00a0%)",
    "IRPF income tax": "Einkommensteuer (IRPF)",
    "Net pay after the Renta": "Netto nach der Renta",
    "Effective rate (Social Security + IRPF)": "Abzüge insgesamt (Sozialabgaben + IRPF)",
    "Tax on your next euro (IRPF)": "Steuer auf den nächsten Euro (IRPF)",
    "IRPF withheld on your payslips": "IRPF-Einbehalt vom Gehalt",
    "Expected Renta refund": "Erstattung mit der Renta",
    "Expected Renta payment": "Nachzahlung mit der Renta",
    "What the employer pays in total": "Kosten für den Arbeitgeber",
    "{amount} gross in every region": "{amount} brutto in jeder Region",
    "Net pay after the Renta, best first. Madrid is highlighted.": "Netto nach der Renta, der höchste Betrag zuerst. Madrid ist markiert.",
    "Neighbouring wages": "Benachbarte Gehälter",
    "Estimate based on the {year} Social Security rates and AEAT IRPF scales; regional deductions are not included. Not tax advice.": "Schätzung nach den Beitragssätzen der Sozialversicherung {year} und den IRPF-Tarifen des Finanzamts (Agencia Tributaria), ohne regionale Abzüge. Keine Steuerberatung.",
    # calculator-autonomo.html
    "Autónomo Tax Calculator Spain": "Autónomo-Rechner Spanien",
    "Taxes for autónomos in Spain, whether you freelance or are self-employed: Social Security quota + IRPF by region, income and family situation.": "Beitrag zur Sozialversicherung und Einkommensteuer (IRPF), wenn du in Spanien selbstständig bist (autónomo), berechnet nach Region, Gewinn und Familie.",
    "Annual net revenues": "Gewinn im Jahr",
    "Your total annual net revenue before any deductions. This is the starting point for all calculations — SS bracket, expenses deduction, and IRPF base are all derived from this figure.": "Dein Gewinn im Jahr, also Einnahmen minus Betriebsausgaben, vor allen weiteren Abzügen. Daraus ergibt sich alles andere: Beitragsstufe, Pauschale und Bemessungsgrundlage der IRPF.",
    "Tax region": "Region",
    "Your autonomous community determines the regional half of your IRPF. Each region sets its own tax brackets and rates independently. Madrid is the lowest (top rate ~20.5%), Valencia among the highest (top rate ~29.5%).": "Von deiner autonomen Gemeinschaft hängt die regionale Hälfte der IRPF ab. Jede Region legt Stufen und Sätze selbst fest. Am niedrigsten sind sie in Madrid (Höchstsatz ca. 20,5\u00a0%), mit am höchsten in der Region Valencia (ca. 29,5\u00a0%).",
    "Navarre and the Basque Country use a separate foral tax system and aren't supported yet.": "Navarra und das Baskenland haben ein eigenes Steuersystem (régimen foral) und fehlen hier noch.",
    "Autónomo type": "Art der Selbstständigkeit",
    "Affects the SS bracket deduction: Individual = 7% of revenue (no cap). Director of your own SL = 3% (no cap). IRPF always uses a flat 10% deduction for everyone, on net profit after Social Security (max €3,000 in 2026).": "Davon hängt der Abzug für die Beitragsstufe ab: normaler Autónomo 7\u00a0% vom Gewinn, Autónomo mit eigener Firma (SL) 3\u00a0%, beide ohne Obergrenze. Für die IRPF gilt für alle eine Pauschale von 10\u00a0% auf den Gewinn nach Sozialversicherung (2026 höchstens 3.000\u00a0€).",
    "Individual freelancer": "Normaler Autónomo",
    "Company director / shareholder": "Mit eigener Firma",
    "Time as autónomo": "Zeit als Autónomo",
    "New autonomos (first 12 months) pay a flat Tarifa Plana of €80/month plus the MEI levy, about €88.65/month in 2026. After month 12, the standard bracket-based quota applies.": "Neue Autónomos zahlen in den ersten 12 Monaten den ermäßigten Beitrag (tarifa plana) von 80\u00a0€ im Monat plus MEI-Zuschlag, 2026 zusammen rund 88,65\u00a0€. Danach gilt der reguläre Beitrag deiner Stufe.",
    "< 1 year (tarifa plana ≈ €89/mo)": "< 1 Jahr (Tarifa plana ≈ 89\u00a0€/Monat)",
    "1–2 years": "1–2 Jahre",
    "> 2 years": "> 2 Jahre",
    "Personal circumstances (optional)": "Persönliche Angaben (freiwillig)",
    "Age affects your personal minimum allowance, which reduces IRPF. Under 65: base €5,550. Age 65–74: +€1,150. Age 75+: +€1,400 additional. These are the state amounts; Madrid, Valencia, Andalucía and some other regions use higher ones for the regional half.": "Vom Alter hängt dein persönlicher Freibetrag ab, der die IRPF senkt. Unter 65: 5.550\u00a0€. 65–74: +1.150\u00a0€. Ab 75: weitere +1.400\u00a0€. Das sind die staatlichen Beträge. Madrid, Valencia, Andalusien und einige andere Regionen setzen für ihre Hälfte höhere an.",
    "Dependent children": "Kinder",
    "Dependent children (under 25, living with you, income under €8,000/yr) increase your personal minimum: 1st child +€2,400 · 2nd +€2,700 · 3rd +€4,000 · 4th+ +€4,500 each (state amounts; several regions use higher ones for the regional half).": "Kinder unter 25, die bei dir leben und weniger als 8.000\u00a0€ im Jahr verdienen, erhöhen deinen Freibetrag: 1. Kind +2.400\u00a0€ · 2. Kind +2.700\u00a0€ · 3. Kind +4.000\u00a0€ · ab dem 4. je +4.500\u00a0€ (staatliche Beträge, einige Regionen setzen für ihre Hälfte höhere an).",
    "Of which under 3 years old": "Davon unter 3 Jahren",
    "Each child under 3 adds an extra €2,800 (state amount; higher in some regions) to your personal minimum on top of the base child allowance. Must not exceed the total number of dependent children.": "Jedes Kind unter 3 erhöht deinen Freibetrag um weitere 2.800\u00a0€ (staatlicher Betrag, in manchen Regionen mehr). Höchstens so viele wie oben unter „Kinder“.",
    "Disability level": "Grad der Behinderung",
    "Disability allowances added to your personal minimum: 33–64% disability +€3,000 (plus €3,000 more with reduced mobility, total €6,000) · 65%+ disability +€12,000 always (€9,000 + €3,000 mobility supplement).": "So steigt dein Freibetrag: bei 33–64\u00a0% Behinderung +3.000\u00a0€ (mit eingeschränkter Mobilität weitere 3.000\u00a0€, zusammen 6.000\u00a0€) · ab 65\u00a0% immer +12.000\u00a0€ (9.000\u00a0€ + 3.000\u00a0€ für die Mobilität).",
    "None": "Keine",
    "33%+ (moderate)": "Ab 33\u00a0%",
    "65%+ (severe)": "Ab 65\u00a0%",
    "Reduced mobility": "Eingeschränkte Mobilität",
    "Reduced mobility (movilidad reducida) or need for third-party assistance: adds €3,000 on top of a 33–64% disability allowance (total €6,000). At 65%+ disability the €3,000 supplement applies automatically.": "Eingeschränkte Mobilität (movilidad reducida) oder Hilfe durch andere: 3.000\u00a0€ zusätzlich bei 33–64\u00a0% Behinderung (zusammen 6.000\u00a0€). Ab 65\u00a0% sind die 3.000\u00a0€ automatisch dabei.",
    "Dependent parents 65+": "Eltern über 65",
    "Each cohabiting parent over 65 (or disabled, any age) adds €1,150. They must live with you and have annual income under €8,000 (excl. exempt income).": "Für jeden Elternteil über 65, der bei dir lebt, kommen 1.150\u00a0€ dazu, bei Behinderung in jedem Alter. Das eigene Einkommen muss unter 8.000\u00a0€ im Jahr liegen (ohne steuerfreie Einkünfte).",
    "Of which over 75": "Davon über 75",
    "Each cohabiting parent over 75 adds an extra €1,400 on top of the €1,150 above. Cannot exceed the number of dependent parents 65+. Same cohabitation and income conditions apply.": "Für jeden Elternteil über 75, der bei dir lebt, kommen zu den 1.150\u00a0€ weitere 1.400\u00a0€ dazu. Höchstens so viele wie oben unter „Eltern über 65“. Es gelten dieselben Bedingungen.",
    "Tarifa plana — flat €80/month for first 12 months, plus the MEI levy (≈ €88.65/month charged). €80 was set for 2023–2025; no 2026 rule has fixed a new amount yet, so this is an estimate.": "Tarifa plana: pauschal 80\u00a0€ im Monat in den ersten 12 Monaten plus MEI-Zuschlag (abgebucht werden ≈ 88,65\u00a0€). Die 80\u00a0€ galten für 2023–2025. Für 2026 ist noch kein neuer Betrag festgelegt, deshalb ist das eine Schätzung.",
    "60% Ceuta/Melilla reduction applied (art. 68.4 LIRPF). It covers income earned in Ceuta or Melilla, so this assumes your activity is carried on there.": "Die Ermäßigung von 60\u00a0% für Ceuta und Melilla ist eingerechnet (Art.\u00a068.4 LIRPF). Sie gilt für dort verdientes Einkommen. Der Rechner nimmt also an, dass du dort arbeitest.",
    "Net take-home": "Das bleibt dir netto",
    "Monthly SS": "Beitrag im Monat",
    "SS bracket": "Stufe",
    "Total IRPF": "IRPF gesamt",
    "effective rate": "effektiv",
    "Total tax burden": "Abzüge insgesamt",
    "SS": "Beitrag",
    "Net": "Netto",
    "Gross revenues": "Gewinn",
    "Social Security (annual)": "Autónomo-Beitrag (Jahr)",
    "General expenses deduction (IRPF · 10% after SS)": "Pauschale für die IRPF (10\u00a0% nach Beitrag)",
    "SS bracket basis (expenses deduction)": "Pauschale für die Beitragsstufe",
    "Reduced net income": "Bemessungs\u00adgrundlage der IRPF",
    "IRPF — state component": "IRPF, staatlicher Teil",
    "IRPF — regional component": "IRPF, regionaler Teil",
    "How IRPF is calculated": "So wird die IRPF berechnet",
    "Effective SS rate:": "Beitrag in % vom Gewinn:",
    "Effective IRPF rate:": "Effektiver IRPF-Satz:",
    "Total tax burden:": "Abzüge insgesamt:",
    "Results are approximate and for educational purposes only. Tax rules change frequently. Consult a gestor or tax advisor for professional advice.": "Die Ergebnisse sind ungefähr und dienen nur zur Orientierung. Steuerregeln ändern sich oft. Fachlichen Rat bekommst du in einer Gestoría oder einem Steuerbüro.",
    "Know a fellow autónomo? Share this calculator.": "Kennst du andere Autónomos? Teile diesen Rechner.",
    # calculator-autonomo-amount.html
    "Assumes {year} rules, an established autónomo (2+ years), individual, living in Madrid, age 35, no dependants. Net revenue means income after business expenses, before Social Security and IRPF.": "Gerechnet nach den Regeln für {year}: normaler Autónomo, seit mindestens 2 Jahren selbstständig, 35 Jahre alt, Wohnort Madrid, ohne Kinder oder andere Angehörige, die du versorgst. Gewinn heißt Einnahmen minus Betriebsausgaben, vor Sozialversicherung und IRPF.",
    "Net revenue needed a year": "Nötiger Gewinn im Jahr",
    "First year, tarifa plana": "Im ersten Jahr (Tarifa plana)",
    "You take home": "Dir bleiben netto",
    "a month after quota and IRPF": "im Monat nach Beitrag und IRPF",
    "Net a month, established": "Netto im Monat, regulär",
    "{amount} quota a month": "{amount} Beitrag im Monat",
    "Net a month, tarifa plana": "Netto im Monat, Tarifa plana",
    "first 12 months, €80 + MEI quota": "erste 12 Monate, 80\u00a0€ plus MEI-Zuschlag",
    "from {amount} net revenue": "von {amount} Gewinn",
    "From {amount} net revenue to take-home pay": "Von {amount} Gewinn zum Netto",
    "Net revenue": "Gewinn",
    "Social Security quota ({amount} a month, bracket {bracket})": "Autónomo-Beitrag ({amount} im Monat, Stufe {bracket})",
    "IRPF income tax ({rate} of revenue)": "Einkommensteuer IRPF ({rate} vom Gewinn)",
    "Take-home pay": "Netto",
    "Total burden (Social Security + IRPF)": "Abzüge insgesamt (Beitrag + IRPF)",
    "IRPF taxable base (after quota and {amount} allowance)": "Bemessungsgrundlage der IRPF (nach Beitrag und {amount} Pauschale)",
    "Personal minimum": "Persönlicher Freibetrag",
    "{amount} net revenue in every region": "{amount} Gewinn in jeder Region",
    "Take-home pay after Social Security and IRPF, best first. Madrid is highlighted.": "Netto nach Beitrag und IRPF, der höchste Betrag zuerst. Madrid ist markiert.",
    "Take-home pay by region, scrolls horizontally": "Netto nach Region, seitlich scrollbar",
    "Neighbouring amounts": "Benachbarte Beträge",
    # calculator-property-buying-cost.html
    "Spain Property Buying Cost Calculator": "Rechner für Kaufnebenkosten in Spanien",
    "ITP, IVA/IGIC & AJD stamp duty plus notary and registry fees — by region.": "Berechne die Kaufnebenkosten in Spanien für jede Region: Grunderwerbsteuer (ITP) oder beim Neubau IVA oder IGIC und Stempelsteuer (AJD), dazu Notar und Grundbuch.",
    "Property price": "Kaufpreis",
    "The agreed purchase price of the property. All taxes (ITP, IVA/IGIC, AJD) are calculated as a percentage of this figure. Minimum €10,000.": "Der vereinbarte Kaufpreis. Alle Steuern (ITP, IVA/IGIC, AJD) sind ein Prozentsatz davon. Mindestens 10.000\u00a0€.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%). Madrid and Navarre are among the cheapest at 6% ITP; Catalunya tops out at 13% on high-value resales.": "Die Sätze der Grunderwerbsteuer (ITP, 3–13\u00a0%) und der Stempelsteuer (AJD, 0–1,5\u00a0%) legt die autonome Gemeinschaft fest. Madrid und Navarra gehören mit 6\u00a0% ITP zu den günstigsten. In Katalonien sind es bei teuren Bestandsimmobilien bis zu 13\u00a0%.",
    "ITP rates shown are general rates — reduced rates may apply for first homes, under-35s, families and rural areas.": "Gezeigt werden die allgemeinen ITP-Sätze. Für die erste eigene Immobilie, Käufer unter 35, Familien und ländliche Gebiete gelten manchmal ermäßigte Sätze.",
    "Resale (second-hand) homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.": "Bei Bestandsimmobilien zahlst du Grunderwerbsteuer (ITP), bei Neubauten 10\u00a0% IVA plus Stempelsteuer (AJD). ITP und IVA zusammen zahlst du nie. Statt der IVA gelten auf den Kanaren 7\u00a0% IGIC und in Ceuta (0,5\u00a0%) und Melilla (4\u00a0%) die IPSI.",
    "Resale (second-hand)": "Bestandsimmobilie",
    "New build": "Neubau",
    "Calculate buying costs": "Kaufnebenkosten berechnen",
    "Total buying costs": "Kaufnebenkosten gesamt",
    "Total taxes": "Steuern gesamt",
    "Notary & Registry": "Notar und Grundbuch",
    "Cost breakdown": "Kosten im Detail",
    "You may qualify for a reduced rate": "Vielleicht gilt für dich ein ermäßigter Satz",
    "Reduced ITP or AJD rates may apply if: you are under 35, this is your first home, you have a large family (3+ children) or a disability ≥33%. Check with your regional tax authority (comunidad autónoma).": "Ermäßigte Sätze bei ITP oder AJD sind möglich, wenn du unter 35 bist, deine erste Immobilie kaufst, eine kinderreiche Familie (ab 3 Kindern) oder eine Behinderung ab 33\u00a0% hast. Frag beim Finanzamt deiner Region (comunidad autónoma) nach.",
    "Buying in Spain? Share this calculator.": "Kennst du jemanden, der in Spanien kaufen will? Teile diesen Rechner.",
    # calculator-rental-yield.html
    "Spain Rental Yield Calculator": "Mietrendite-Rechner für Spanien",
    "Net rental yield after tax, gross yield, cash-on-cash, IRR and monthly cash flow — for residents and non-residents, with Spanish purchase, rental and sale taxes.": "Was eine Mietwohnung in Spanien bringt: Brutto- und Nettomietrendite, Eigenkapitalrendite (Cash-on-Cash), interner Zinsfuß (IRR) und Cashflow im Monat. Die spanischen Steuern bei Kauf, Vermietung und Verkauf sind eingerechnet, für Residenten und Nichtresidenten.",
    "Jump to results ↓": "Zum Ergebnis ↓",
    "Purchase": "Kauf",
    "Purchase price": "Kaufpreis",
    "The agreed price of the property. Purchase taxes are calculated on it. Minimum €10,000.": "Der vereinbarte Preis der Immobilie. Davon werden die Steuern beim Kauf berechnet. Mindestens 10.000\u00a0€.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%) used for the purchase.": "Die Sätze der Grunderwerbsteuer (ITP, 3–13\u00a0%) und der Stempelsteuer (AJD, 0–1,5\u00a0%) legt die autonome Gemeinschaft fest.",
    "Resale homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.": "Bei Bestandsimmobilien zahlst du Grunderwerbsteuer (ITP), bei Neubauten 10\u00a0% IVA plus Stempelsteuer (AJD). ITP und IVA zusammen zahlst du nie. Statt der IVA gelten auf den Kanaren 7\u00a0% IGIC und in Ceuta (0,5\u00a0%) und Melilla (4\u00a0%) die IPSI.",
    "Resale": "Bestand",
    "Closing costs": "Übrige Kaufnebenkosten",
    "Notary, land registry, gestoría and valuation, as a percentage of the price. Purchase tax is added separately. 1.5–2.5% is typical.": "Notar, Grundbuch, Gestoría und Wertgutachten in Prozent vom Preis. Die Steuer beim Kauf kommt extra dazu. Üblich sind 1,5–2,5\u00a0%.",
    "Include renovation": "Mit Renovierung",
    "Add an initial renovation. It is added to your cash outlay and amortized separately, and the flat is not rented during the works.": "Eine Renovierung gleich nach dem Kauf. Sie erhöht das nötige Eigenkapital und wird getrennt abgeschrieben. Während der Arbeiten ist die Wohnung nicht vermietet.",
    "Renovation cost": "Kosten der Renovierung",
    "Works duration": "Dauer der Arbeiten",
    "Months of the first year without rent.": "Monate ohne Miete im ersten Jahr.",
    "Value after repairs": "Wert nach Renovierung",
    "Estimated market value once the works are done. The sale price grows from this value.": "Geschätzter Marktwert nach den Arbeiten. Von diesem Wert aus steigt der Verkaufspreis.",
    "Rent & costs": "Miete und Kosten",
    "Monthly rent": "Miete im Monat",
    "Rent you charge per month in year 1, before vacancy.": "Deine Monatsmiete im 1. Jahr, vor Leerstand.",
    "Vacancy": "Leerstand",
    "Share of the year the flat stands empty or unpaid.": "Anteil des Jahres, in dem die Wohnung leer steht oder keine Miete kommt.",
    "Rent growth": "Mietsteigerung",
    "Yearly rent increase. Regulated residential leases are limited by the rent-update index.": "Mieterhöhung pro Jahr. Bei regulierten Wohnmietverträgen begrenzt sie der Index für Mietanpassungen.",
    "IBI": "Grundsteuer (IBI)",
    "Annual municipal property tax (Impuesto sobre Bienes Inmuebles).": "Jährliche Steuer der Gemeinde auf Immobilien (Impuesto sobre Bienes Inmuebles).",
    "Community fee": "Hausgeld",
    "Monthly homeowners association fee.": "Monatlicher Beitrag an die Eigentümergemeinschaft (comunidad).",
    "Home insurance": "Wohnungs\u00adversicherung",
    "Rent insurance": "Mietausfall\u00adversicherung",
    "Optional non-payment insurance.": "Freiwillige Versicherung, falls der Mieter nicht zahlt.",
    "Maintenance": "Instandhaltung",
    "Repairs and upkeep as a percentage of rent.": "Reparaturen und Pflege in Prozent der Miete.",
    "Management": "Verwaltung",
    "Property manager fee as a percentage of rent. 0 if you self-manage.": "Honorar der Hausverwaltung in Prozent der Miete. 0, wenn du dich selbst kümmerst.",
    "Expense growth": "Kostensteigerung",
    "Yearly increase of IBI, community fee and insurance. Maintenance and management follow the rent.": "Um so viel steigen IBI, Hausgeld und Versicherung pro Jahr. Instandhaltung und Verwaltung steigen mit der Miete.",
    "Rent and expense growth start in year 2, so the year-1 yields and monthly cash flow stay the same. They move the IRR, profit when sold, the chart and the year-by-year table.": "Miet- und Kostensteigerung zählen ab dem 2. Jahr. Die Renditen und der monatliche Cashflow im 1. Jahr bleiben also gleich. Es ändern sich IRR, Gewinn nach Verkauf, Diagramm und Jahrestabelle.",
    "Financing": "Finanzierung",
    "Use a mortgage": "Mit Hypothek",
    "Down payment": "Eigenanteil",
    "Share of the price paid in cash. Taxes and costs are paid in cash on top.": "Anteil am Preis, den du aus eigener Tasche zahlst. Steuern und Nebenkosten kommen noch dazu.",
    "Interest rate": "Zinssatz",
    "Fixed annual rate.": "Fester Jahreszins.",
    "Term": "Laufzeit",
    "Opening fee": "Abschlussgebühr",
    "One-off bank fee, paid in cash.": "Einmalige Gebühr der Bank, aus eigener Tasche bezahlt.",
    "Tax residency": "Steuerlicher Wohnsitz",
    "Residents pay IRPF at their marginal rate. Non-residents pay IRNR: 19% (EU/EEA, on net income) or 24% (outside the EU/EEA, on gross rent).": "Residenten zahlen IRPF zu ihrem Grenzsteuersatz. Nichtresidenten zahlen IRNR: 19\u00a0% (EU/EWR, auf den Überschuss) oder 24\u00a0% (außerhalb von EU/EWR, auf die volle Miete).",
    "Spanish resident": "Resident in Spanien",
    "Non-resident (EU/EEA)": "Nichtresident (EU/EWR)",
    "Non-resident (outside EU/EEA)": "Nichtresident (außerhalb EU/EWR)",
    "Marginal IRPF rate": "Grenzsteuersatz (IRPF)",
    "The rate on your next euro of income (state + regional), typically 19–47%. Rental income is added on top of your other income.": "Der Satz auf deinen nächsten Euro Einkommen (Staat + Region), meist 19–47\u00a0%. Die Mieteinnahmen kommen zu deinem übrigen Einkommen dazu.",
    "Rental reduction": "Abzug für Vermietung",
    "50%: standard long-term home let. 60%: renovated in the last 2 years, or lease signed before 26 May 2023. 70% / 90%: stressed housing zones, if conditions are met. A new 15–100% scale (RDL 29/2026) applies to leases signed from 1 December 2026. It is not modelled here, see the FAQ.": "50\u00a0%: normale dauerhafte Vermietung. 60\u00a0%: in den letzten 2 Jahren renoviert oder Mietvertrag vor dem 26. Mai 2023 unterschrieben. 70\u00a0% / 90\u00a0%: Gebiete mit angespanntem Wohnungsmarkt (zona tensionada), wenn die Bedingungen erfüllt sind. Für Verträge ab dem 1. Dezember 2026 gilt eine neue Staffel von 15–100\u00a0% (RDL 29/2026). Sie ist hier noch nicht enthalten, siehe Häufige Fragen.",
    "Apply the Audiencia Nacional 2025 ruling (net base, under appeal)": "Urteil der Audiencia Nacional von 2025 anwenden (auf den Überschuss, nicht rechtskräftig)",
    "Judgment of 28 July 2025 (rec. 636/2021) lets non-EU owners deduct expenses. The Supreme Court has admitted an appeal, so the current rule is 24% on gross rent. Tick to see the best case: 24% on net income.": "Nach dem Urteil vom 28. Juli 2025 (rec. 636/2021) dürfen auch Eigentümer von außerhalb der EU Ausgaben abziehen. Der Oberste Gerichtshof hat ein Rechtsmittel zugelassen, deshalb gelten weiter 24\u00a0% auf die volle Miete. Mit Häkchen siehst du den besten Fall: 24\u00a0% auf den Überschuss.",
    "Building share of value": "Gebäudeanteil",
    "Amortization applies to the building only, not the land. Use the construction value ÷ total cadastral value from your IBI bill (valor catastral). 70% is a common default.": "Abgeschrieben wird nur das Gebäude, nicht das Grundstück. Teile auf deinem IBI-Bescheid den Wert des Gebäudes durch den gesamten Katasterwert (valor catastral). 70\u00a0% sind ein üblicher Richtwert.",
    "Exit": "Verkauf",
    "Holding period": "Haltedauer",
    "Years until you sell (1–50).": "Jahre bis zum Verkauf (1–50).",
    "Property value growth": "Wertsteigerung",
    "Average yearly increase of the property value.": "Um so viel steigt der Wert der Immobilie im Schnitt pro Jahr.",
    "Selling costs": "Verkaufskosten",
    "Agent fee and other costs of selling, as a percentage of the sale price.": "Maklerprovision und andere Kosten in Prozent vom Verkaufspreis.",
    "Municipal plusvalía": "Plusvalía municipal",
    "Local land-value gain tax (plusvalía municipal), paid by the seller. Depends on your town and cadastral data; enter your own estimate.": "Kommunale Wertzuwachssteuer (plusvalía municipal), die der Verkäufer zahlt. Sie hängt von Gemeinde und Katasterdaten ab. Trag deine eigene Schätzung ein.",
    "Net yield": "Netto\u00admiet\u00adrendite",
    "after expenses & tax, year 1": "nach Kosten und Steuern, 1. Jahr",
    "Gross yield": "Brutto\u00admiet\u00adrendite",
    "rent ÷ price": "Miete ÷ Preis",
    "Cash-on-cash": "Cash-on-Cash",
    "year 1, on cash invested": "1. Jahr, auf das Eigenkapital",
    "Cash flow / month": "Cashflow im Monat",
    "year 1, after tax": "1. Jahr, nach Steuern",
    "incl. sale": "mit Verkauf",
    "Cash needed up front": "Nötiges Eigenkapital",
    "Profit when sold": "Gewinn nach Verkauf",
    "Your position year by year": "Dein Stand Jahr für Jahr",
    "Total net position (cash + property)": "Gesamtbilanz (Geld + Immobilie)",
    "Cumulative net cash flow + net equity (value − mortgage).": "Summierter Cashflow + Eigenkapital in der Immobilie (Wert minus Restschuld).",
    "Total equity / asset value": "Eigenkapital in der Immobilie",
    "Property value with yearly appreciation, minus the mortgage still owed.": "Wert der Immobilie samt Wertsteigerung, minus Restschuld der Hypothek.",
    "Cumulative net cash flow": "Summierter Cashflow",
    "Rent after costs, mortgage and tax, minus the cash you put in up front.": "Miete nach Kosten, Hypothek und Steuern, minus das eingesetzte Eigenkapital.",
    "Invested capital": "Investiertes Kapital",
    "Initial cash outlay + mortgage principal repaid to date.": "Eigenkapital am Anfang + bisher getilgte Hypothek.",
    "Years since purchase. Tap or hover the chart to read a year.": "Jahre seit dem Kauf. Tipp auf das Diagramm oder fahr mit der Maus darüber, um ein Jahr abzulesen.",
    "Year-1 rental tax": "Steuer auf die Miete im 1. Jahr",
    "Over {n} years": {"one": "Bilanz nach {n} Jahr", "other": "Bilanz nach {n} Jahren"},
    "Year-by-year table": "Jahrestabelle",
    "Year-by-year cash flow table, scrolls horizontally": "Cashflow Jahr für Jahr, seitlich scrollbar",
    "Year": "Jahr",
    "Rent": "Miete",
    "Expenses": "Kosten",
    "Mortgage": "Hypothek",
    "Interest": "Zinsen",
    "Tax": "Steuer",
    "Cash flow": "Cashflow",
    "Cumulative": "Summiert",
    "IRR": "IRR",
    "NOI": "NOI",
    "Net operating income": "Miete nach laufenden Kosten (net operating income)",
    "Renting out a flat in Spain? Share this calculator.": "Kennst du jemanden, der in Spanien vermietet? Teile diesen Rechner.",
    # calculator-rental-yield-amount.html
    "Net yield, resident": "Nettomietrendite für Residenten",
    "after costs and tax, year 1": "nach Kosten und Steuern, 1. Jahr",
    "{rent} a month, {annual} a year": "{rent} im Monat, {annual} im Jahr",
    "Cash flow a month": "Cashflow im Monat",
    "after costs and tax, no mortgage": "nach Kosten und Steuern, ohne Hypothek",
    "Rent needed on a {amount} property": "Nötige Miete bei {amount} Kaufpreis",
    "Monthly rent for each target gross yield and the net yield it leaves, by tax status. The {pct} row is the Spanish average.": "Wie viel Miete im Monat du für welche Bruttomietrendite brauchst und was davon netto bleibt, je nach Steuerstatus. Der spanische Durchschnitt liegt bei {pct}.",
    "Rent needed by target yield, scrolls horizontally": "Nötige Miete nach Rendite, seitlich scrollbar",
    "Rent a month": "Miete im Monat",
    "Rent a year": "Miete im Jahr",
    "Net, resident": "Netto, Resident",
    "Net, EU/EEA": "Netto, EU/EWR",
    "Net, non-EU": "Netto, Nicht-EU",
    "From {rent} a month to net yield": "Von {rent} im Monat zur Nettomietrendite",
    "Rent after 5% vacancy, minus running costs": "Miete nach 5\u00a0% Leerstand und laufenden Kosten",
    "Rental tax, Spanish resident": "Steuer auf die Miete, Resident",
    "Rental tax, EU/EEA non-resident (19%)": "Steuer auf die Miete, EU/EWR (19\u00a0%)",
    "Rental tax, non-EU non-resident (24% on gross rent)": "Steuer auf die Miete, Nicht-EU (24\u00a0% auf die volle Miete)",
    "Net yield: resident / EU/EEA / non-EU": "Nettomietrendite: Resident / EU/EWR / Nicht-EU",
    "Purchase tax (ITP, Madrid)": "Steuer beim Kauf (ITP, Madrid)",
    "Closing costs (2%)": "Übrige Kaufnebenkosten (2\u00a0%)",
    "Total invested": "Investition gesamt",
    "IRR over 30 years, incl. sale": "IRR über 30 Jahre, mit Verkauf",
    "{amount} property in every region": "Immobilie für {amount} in jeder Region",
    "Net yield for a resident at {rent} a month, best first. Madrid is highlighted. Only the purchase tax changes.": "Nettomietrendite für Residenten bei {rent} Miete im Monat, der höchste Wert zuerst. Madrid ist markiert. Nur die Steuer beim Kauf ist verschieden.",
    "Net yield by region, scrolls horizontally": "Nettomietrendite nach Region, seitlich scrollbar",
    "Purchase tax": "Steuer beim Kauf",
    "Neighbouring prices": "Benachbarte Preise",
    "Estimate based on {year} rules: regional ITP tables, art. 23.2 LIRPF reduction, IRNR rates of 19% and 24%. Rent is rounded to €5. Not tax advice. Last tax data verification: October 2026.": "Schätzung nach den Regeln für {year}: regionale ITP-Tabellen, Abzug für Vermietung (Art.\u00a023.2 LIRPF), IRNR-Sätze von 19\u00a0% und 24\u00a0%. Mieten sind auf 5\u00a0€ gerundet. Keine Steuerberatung. Steuerdaten zuletzt geprüft: Oktober 2026.",

    # --- Calculator links in digests ---
    # STORY_TOOLS anchors ("Calculator:" lines in digests)
    "Autónomo tax calculator: your quota and IRPF": "dein Beitrag und deine IRPF als Autónomo",
    "work out what you'd pay as an autónomo": "was du als Autónomo zahlen würdest",
    "self-employed in Spain: estimate your net income": "was Selbstständigen in Spanien netto bleibt",
    "Electricity bill calculator: PVPC vs fixed tariffs": "PVPC und Festpreistarife für Strom im Vergleich",
    "check what your electricity bill should be": "wie hoch deine Stromrechnung sein sollte",
    "compare your power bill with the PVPC": "deine Stromrechnung mit dem PVPC vergleichen",
    "Rental yield calculator: net yield after tax": "Mietrendite in Spanien nach Steuern",
    "does a rental flat in Spain pay off?": "ob sich eine Mietwohnung in Spanien lohnt",
    "work out net rental yield and cash flow": "Nettomietrendite und Cashflow berechnen",
    "Property buying cost calculator: ITP, IVA and fees by region": "Kaufnebenkosten in Spanien: ITP, IVA und Gebühren nach Region",
    "what buying a home in Spain really costs": "was ein Immobilienkauf in Spanien wirklich kostet",
    "estimate taxes and fees on a home purchase": "Steuern und Gebühren beim Immobilienkauf schätzen",
    "Spain net salary calculator: take-home pay after IRPF": "Bruttogehalt in Spanien in netto umrechnen",
    "work out your net salary in Spain": "dein Nettogehalt in Spanien berechnen",
    "what a gross salary means after tax": "was vom Bruttogehalt nach Steuern bleibt",
    # story_amount_pages anchors
    "take-home pay on {amount} gross a month": "was von {amount} brutto im Monat bleibt",
    "net pay on a {amount} gross salary in Spain": "Nettogehalt bei {amount} brutto in Spanien",
    "what an autónomo must bill to take home {amount} a month": "welchen Gewinn du als Autónomo für {amount} netto im Monat brauchst",
    "autónomo net pay on {amount} a year": "was Autónomos von {amount} Gewinn im Jahr bleibt",
    "rental yield on a {amount} property in Spain": "Mietrendite einer Immobilie für {amount} in Spanien",
    # Amount pages: heading of the article links where the page has no video
    "How autónomo tax works": "So funktionieren die Steuern für Autónomos",
}

# (meta title, meta description) per category.
CATEGORY_META = {
    "economy": ("Wirtschaft in Spanien: Inflation, Jobs, BIP | Spanified", "Spaniens Wirtschaft verständlich erklärt: Wachstum, Inflation, Gehälter und Daten der Bank von Spanien. Die Zahlen, die Preise und Erspartes bewegen."),
    "politics": ("Politik in Spanien: Gesetze und Wahlen | Spanified", "Spanische Politik ohne Getöse: Koalitionen, Regionalwahlen, neue Gesetze und das Verhältnis zur EU. Was Madrid beschließt und was das für dich heißt."),
    "work": ("Arbeiten in Spanien: Rechte, Mindestlohn | Spanified", "Arbeit in Spanien: Jobs, Mindestlohn (SMI), Rechte von Beschäftigten, Streiks und Reformen. Für alle, die hier arbeiten oder es vorhaben."),
    "property": ("Immobilien in Spanien: Preise, Hypotheken | Spanified", "Immobilien-News aus Spanien auf Deutsch: Preise nach Region, Mietendeckel, Wohnungsgesetze und Hypotheken. Für Käufer, Mieter und Vermieter."),
    "events": ("Events in Spanien: Feiertage, Feste, Streiks | Spanified", "Was in Spanien ansteht: Feiertage, Feste, Streiks mit Folgen für Reisende und große Kulturereignisse. Der Alltag im Land, kurz zusammengefasst."),
    "health": ("Gesundheit in Spanien: SNS und Wartelisten | Spanified", "Gesundheit in Spanien: Neues aus dem öffentlichen Gesundheitssystem (SNS), Wartelisten, Therapien und Warnungen. Praktisch für alle, die hier leben."),
    "taxes": ("Steuern in Spanien: IRPF, Renta und Fristen | Spanified", "Steuern in Spanien verständlich: IRPF-Stufen, Fristen für Renta und Formular 720, Abzüge und Reformen. Was du zahlst und wann."),
    "visa": ("Visa für Spanien: Nomadenvisum, NIE und TIE | Spanified", "Visa und Aufenthalt in Spanien: Visum für digitale Nomaden, Beckham-Gesetz, NIE und TIE-Karte, neue Regeln. Der Papierkram, verständlich erklärt."),
    "housing": ("Wohnen in Spanien: Mieten und Mieterrechte | Spanified", "Mieten und Wohnen in Spanien: Mietpreise, Mieterrechte (LAU), Zwangsräumungen und regionale Wohnungsprogramme. Was dich als Mieter schützt."),
    "migration": ("Migration in Spanien: Ankünfte und Politik | Spanified", "Migration und das Leben zwischen zwei Ländern: Zahlen zu Ankünften, Integration, Konsulate und Geschichten von Menschen, die kommen oder gehen."),
    "culture": ("Kultur in Spanien: Film, Bücher und Museen | Spanified", "Kultur in Spanien auf Deutsch: Film, Musik, Bücher, Museen, Archäologie, Essen und Feste. Worüber das Land spricht, kurz zusammengefasst."),
    "science": ("Wissenschaft und Natur in Spanien | Spanified", "Wissenschaft und Natur in Spanien: Entdeckungen spanischer Forscher, Raumfahrt, Tiere, Schutzgebiete, Meer und Klima. Verständlich erklärt."),
    "regions": ("Quer durch Spanien: Geschichten aus den Regionen | Spanified", "Geschichten aus ganz Spanien, von Galicien bis zu den Kanaren: lokale Projekte, Traditionen und Entdeckungen, die oft untergehen."),
}

# H1 of the category pages where it says more than the short name used in menus,
# chips and breadcrumbs. Optional; without an entry the H1 is that name.
CATEGORY_H1 = {
    "economy": "Wirtschaft in Spanien",
    "politics": "Politik in Spanien",
    "work": "Arbeiten in Spanien",
    "property": "Immobilien in Spanien",
    "events": "Events in Spanien",
    "health": "Gesundheit in Spanien",
    "taxes": "Steuern in Spanien",
    "visa": "Visa für Spanien",
    "housing": "Wohnen in Spanien",
    "migration": "Migration in Spanien",
    "culture": "Kultur in Spanien",
    "science": "Wissenschaft und Natur in Spanien",
    "regions": "Quer durch Spanien",
}

# Intro paragraph on the category page.
CATEGORY_DESCRIPTIONS = {
    "economy": "Spaniens Wirtschaft ohne Fachjargon: Wachstum, Inflation, Arbeitsmarkt, EU-Gelder und was die Bank von Spanien wirklich sagt. Wir behalten die Zahlen im Blick, von denen Preise, Gehälter und Erspartes abhängen.",
    "politics": "Spanische Politik ohne Getöse: Koalitionen, Regionalwahlen, neue Gesetze und das Verhältnis zur EU. Kurz zusammengefasst, was in Madrid entschieden wurde und was es für die Menschen in Spanien bedeutet.",
    "work": "Arbeit in Spanien: Einstellungen, Rechte von Beschäftigten, Mindestlohn (SMI), Streiks und Reformen. Nützlich, wenn du hier arbeitest oder es vorhast.",
    "property": "Der spanische Immobilienmarkt auf Deutsch: Preise nach Region, Mietendeckel, neue Wohnungsgesetze und Hypotheken. Für Käufer, Mieter und Vermieter.",
    "events": "Was in Spanien ansteht: Feiertage, Feste, Streiks mit Folgen für Reisende und große Ereignisse in Kultur und Sport. Der Alltag im Land, kurz zusammengefasst.",
    "health": "Gesundheit in Spanien: Neues aus dem öffentlichen Gesundheitssystem (SNS), Wartelisten, neue Therapien und Gesundheitswarnungen. Praktisch, egal ob du schon lange hier lebst oder gerade angekommen bist.",
    "taxes": "Steuern in Spanien, verständlich erklärt: IRPF-Stufen, Fristen (Renta, Formular 720), Abzüge und Reformen beim Finanzamt. Was du zahlst, wann du es zahlst und was sich dieses Jahr geändert hat.",
    "visa": "Visa und Aufenthalt in Spanien: Visum für digitale Nomaden, Beckham-Gesetz, NIE und TIE-Karte und neue Einwanderungsregeln. Der ganze Papierkram, verständlich erklärt.",
    "housing": "Mieten und Wohnen in Spanien: Mietpreise, Mieterrechte (LAU), Zahlen zu Zwangsräumungen und regionale Wohnungsprogramme. Wohin sich der Markt bewegt und was dich als Mieter schützt.",
    "migration": "Migration und das Leben zwischen zwei Ländern: Zahlen zu Ankünften, Integration, Konsulate und Geschichten von Menschen, die nach Spanien kommen oder das Land verlassen. Hier geht es um die Menschen hinter der Statistik.",
    "culture": "Kultur in Spanien: Film, Musik, Bücher, Museen, Archäologie, Essen, Feste und Traditionen. Worüber das Land spricht, kurz zusammengefasst.",
    "science": "Wissenschaft und Natur in Spanien: was Forscher hier entdecken, dazu Raumfahrt, Tiere, Schutzgebiete, Meer und Klima. Verständlich erklärt.",
    "regions": "Geschichten aus ganz Spanien, von Galicien bis zu den Kanaren: lokale Projekte, Traditionen, Entdeckungen und Orte im Wandel. Was in den großen Schlagzeilen oft untergeht.",
}

# Lists of (question, answer): the FAQ of /de/subscribe and of the home page.
SUBSCRIBE_FAQ_ITEMS = [
    ("Wie oft bekomme ich eine E-Mail?", "Einmal am Tag, gegen 08:00 Uhr Madrider Zeit, auch am Wochenende."),
    ("Ist das wirklich kostenlos?", "Ja. Es gibt keine Bezahlschranke. Deine E-Mail-Adresse nutzen wir nur, um dir „Spanien am Morgen“ zu schicken. Wir verkaufen sie nie."),
    ("Was passiert nach der Anmeldung?", "Du bekommst sofort eine Bestätigungs-E-Mail. Klick auf den Link darin, dann kommt „Spanien am Morgen“ jeden Tag zu dir. Wenn nach ein paar Minuten nichts da ist, schau im Spam-Ordner oder unter Werbung nach."),
    ("Schreibt das eine KI?", "KI hilft, die spanischen Meldungen zusammenzufassen, und übersetzt sie ins Deutsche. Auswahl und Zusammenfassungen prüft ein Redakteur, bevor die Ausgabe rausgeht. Bei jeder Meldung steht der Link zur Quelle, so kannst du alles selbst nachlesen."),
]

FAQ_ITEMS = [
    ("Wo kann ich Nachrichten aus Spanien auf Deutsch lesen?", "Bei „Spanien am Morgen“: Jeden Morgen erscheint eine kostenlose Ausgabe mit den wichtigsten Themen aus Spanien, online und per E-Mail. Jede Meldung verlinkt auf die spanische Quelle, falls du den ganzen Artikel lesen willst."),
    ("Ist „Spanien am Morgen“ eine Zeitung oder ein Newsletter?", "Ein Newsletter. Wir recherchieren nicht selbst, sondern werten spanische Medien aus, fassen ihre Meldungen auf Deutsch zusammen und verlinken jede Quelle. Dabei hilft KI, und ein Redakteur prüft die Zusammenfassungen vor jedem Versand."),
    ("Welche spanischen Zeitungen wertet ihr aus?", "Überregionale und regionale Medien: El País, Cinco Días, El Mundo, La Vanguardia, elDiario.es, El Confidencial, 20 Minutos, Heraldo, Diario Sur und Expansión, dazu die Agentur Europa Press. Internationales kommt nur vor, wenn es Spanien direkt betrifft. Die Quelle steht bei jeder Meldung."),
    ("Ersetzt „Spanien am Morgen“ eine deutschsprachige Zeitung über Spanien?", "Nein, es ist als Ergänzung gedacht. Du bekommst jeden Tag einen Überblick in fünf Minuten, mit Links zu den Originalberichten. So weißt du schnell, was es zu Mieten, Steuern, Visa und Arbeit Neues gibt, und kannst in der Quelle oder in einer deutschsprachigen Zeitung weiterlesen."),
    ("Welcher deutschsprachige Newsletter über Spanien ist gut?", "„Spanien am Morgen“ ist kostenlos und kommt einmal am Tag, gegen 08:00 Uhr Madrider Zeit, sieben Tage die Woche. In fünf Minuten liest du, was das Leben in Spanien betrifft. Ob er zu dir passt, siehst du am schnellsten, wenn du die neueste Ausgabe online liest. Das geht ohne Anmeldung."),
    ("Was ist Spanified?", "Spanified ist die Website hinter „Spanien am Morgen“, dem kostenlosen Newsletter mit den wichtigsten Nachrichten aus Spanien auf Deutsch: Mieten, Steuern, Visa, Arbeit und Alltag."),
    ("Wie oft erscheint eine neue Ausgabe?", "Jeden Morgen, sieben Tage die Woche. Fünf Minuten beim Kaffee, und du bist auf dem Laufenden."),
    ("Ist das wirklich kostenlos?", "Ja, und das bleibt so. Es gibt keine Bezahlschranke und kein Probeabo."),
    ("In welcher Sprache sind die Texte?", "Auf Deutsch, in klaren, kurzen Sätzen. Die Originale sind spanisch und bei jeder Meldung verlinkt."),
    ("Wo finde ich ältere Ausgaben?", "Alle Ausgaben bleiben online im Archiv, nach Datum sortiert."),
]


# --- Amount pages -------------------------------------------------------------
# Sentences of the programmatic calculator pages. `c` is the page context of
# build.py (net_salary_page_context etc.); every amount in it is formatted.

# "in <region>" with its preposition and article, by region id: "in Madrid",
# "im Baskenland", "auf den Balearen". For another case add a dict like this one.
REGIONS_IN = {
    "andalucia": "in Andalusien",
    "aragon": "in Aragonien",
    "asturias": "in Asturien",
    "baleares": "auf den Balearen",
    "canarias": "auf den Kanaren",
    "cantabria": "in Kantabrien",
    "castilla_la_mancha": "in Kastilien-La Mancha",
    "castilla_leon": "in Kastilien und León",
    "catalunya": "in Katalonien",
    "ceuta": "in Ceuta",
    "comunidad_valenciana": "in der Region Valencia",
    "extremadura": "in der Extremadura",
    "galicia": "in Galicien",
    "la_rioja": "in La Rioja",
    "madrid": "in Madrid",
    "melilla": "in Melilla",
    "murcia": "in Murcia",
    "navarra": "in Navarra",
    "pais_vasco": "im Baskenland",
}


def region_in(c, which):
    """"in Madrid" for region_in(c, "best"). c has <which>_id for best, worst
    (net salary, autónomo), cheapest and dearest (rental yield)."""
    name = c.get(which) or c.get(which + "_name")
    return REGIONS_IN.get(c[which + "_id"]) or f"in {name}"


def net_salary_copy(c):
    amount, year = c["amount_eur"], c["calc_year"]
    if c["kind"] == "monthly":
        title = f"{amount} brutto in netto: {c['net_month']} im Monat in Spanien"
        h1 = f"{amount} brutto in netto in Spanien: {c['net_month']} im Monat ({year})"
        description = (f"{amount} brutto im Monat ({c['gross']} im Jahr) sind in Spanien rund {c['net_month']} netto "
                       f"nach Sozialversicherung und IRPF. Madrid, alle Regionen im Vergleich.")
        answer = (f"{amount} brutto im Monat bei 12 Gehältern sind {c['gross']} im Jahr. Davon bleiben dir {year} rund "
                  f"{c['net_month']} netto im Monat.")
    else:
        title = f"{amount} Jahresbrutto in Spanien: {c['net_month']} netto im Monat"
        h1 = f"{amount} brutto im Jahr in Spanien: {c['net_month']} netto im Monat ({year})"
        description = (f"{amount} brutto im Jahr: rund {c['net_month']} netto im Monat bei 12 Gehältern, {c['payslip14']} bei 14 "
                       f"plus Extragehälter. Madrid, ohne Kinder, alle Regionen.")
        answer = (f"Von {amount} brutto im Jahr bleiben dir {year} bei 12 Gehältern rund {c['net_month']} netto im Monat, "
                  f"also {c['net_year']} im Jahr.")
    return {"h1": h1, "title": title, "description": description, "answer": answer,
            "faqs": net_salary_faqs(c)}


def net_salary_faqs(c):
    a = c["amount_eur"] + " brutto" + (" im Monat" if c["kind"] == "monthly" else "")
    g = c["gross"]
    zero = "0\u00a0€"
    if abs(c["refund_value"]) < 1 and c["irpf"] == zero:
        refund = (f"Nein, es gibt nichts zurückzuholen. Bei {g} Bruttogehalt wird in Madrid keine IRPF einbehalten, und du musst "
                  f"auch keine zahlen.")
    elif abs(c["refund_value"]) < 1:
        refund = (f"Es geht ungefähr auf. Bei {g} Bruttogehalt wird in Madrid übers Jahr fast genau so viel einbehalten, "
                  f"wie du an Steuer zahlen musst.")
    elif c["refund_value"] > 0:
        refund = (f"Wahrscheinlich ja. Bei {g} Bruttogehalt wird übers Jahr etwas mehr einbehalten, als du an Steuer zahlen musst. "
                  f"In Madrid bekommst du mit der Steuererklärung (Renta) rund {c['refund']} zurück.")
    else:
        refund = (f"Wahrscheinlich nicht. Bei {g} Bruttogehalt wird übers Jahr etwas weniger einbehalten, als du an Steuer zahlen musst. "
                  f"In Madrid zahlst du mit der Steuererklärung (Renta) rund {c['refund']} nach.")
    # Low salaries owe no IRPF in most regions: there is no best one to name.
    untaxed = sum(row["irpf"] == zero for row in c["regions"])
    if untaxed == len(c["regions"]):
        region = f"Das ist überall gleich: Bei {g} brutto zahlst du in keiner Region IRPF, es bleiben {c['net_year']} netto im Jahr."
    elif c["best_net"] == c["ceuta_net"]:
        region = (f"In {untaxed} von {len(c['regions'])} Regionen zahlst du bei {g} brutto gar keine IRPF, dort bleiben "
                  f"{c['best_net']} netto im Jahr. Am wenigsten bleibt {region_in(c, 'worst')} ({c['worst_net']}). "
                  f"Der Unterschied beträgt {c['spread']} im Jahr.")
    else:
        region = (f"In Ceuta und Melilla, denn dort zahlst du nur 40\u00a0% der IRPF ({c['ceuta_net']} netto im Jahr). Unter den "
                  f"übrigen Regionen bleibt {region_in(c, 'best')} am meisten ({c['best_net']}) und {region_in(c, 'worst')} am "
                  f"wenigsten ({c['worst_net']}). Der Unterschied beträgt {c['spread']} im Jahr.")
    return [
        (f"Wie viel netto sind {a} in Spanien?",
         f"Von {g} brutto im Jahr bleiben {c['net_year']} netto, bei 12 Gehältern rund {c['net_month']} im Monat. "
         f"Abgezogen sind {c['ss']} Sozialversicherungsbeiträge und {c['irpf']} Einkommensteuer (IRPF), "
         f"nach den Regeln für {c['calc_year']}, für Madrid, ohne Kinder und mit unbefristetem Vertrag."),
        (f"Was ist bei {g} besser: 12 oder 14 Gehälter?",
         f"Im Jahr kommt dasselbe heraus. Bei 12 Gehältern stehen {c['payslip12']} netto auf jeder Gehaltsabrechnung. Bei 14 sind es "
         f"{c['payslip14']} in den 12 normalen Monaten, dazu zwei Extragehälter von {c['extra14']}, meist im Juni und im Dezember."),
        (f"In welcher Region zahlst du bei {g} am wenigsten Steuern?",
         region),
        (f"Bekommst du bei {g} mit der Renta Geld zurück?",
         refund + " Das hängt von deiner Region und deiner Familie ab. Rechne deinen Fall am besten im Rechner durch."),
    ]


def rental_yield_copy(c):
    price, year = c["amount_label"], c["calc_year"]
    return {
        "h1": f"Mietrendite einer Wohnung für {price} in Spanien ({year})",
        "title": f"Wohnung für {price} in Spanien: Mietrendite und Miete",
        "description": (f"Wohnung für {price}, Miete {c['rent']} im Monat: {c['gross']} brutto, rund {c['net_res']} netto "
                        f"in Madrid. Nötige Miete für 4 bis 8\u00a0% Rendite."),
        "answer": (f"Eine Wohnung für {price} bringt bei {c['rent']} Miete im Monat {c['gross']} Bruttomietrendite. Nach Kosten und "
                   f"Steuern bleiben einem Residenten in Madrid rund {c['net_res']} netto."
                   + (f" Für 6\u00a0% brutto brauchst du {c['rent6']} Miete im Monat." if c["rent6"] else "")),
        "faqs": rental_yield_faqs(c),
    }


def rental_yield_faqs(c):
    a = c["amount_label"]
    return [
        (f"Welche Miete brauchst du bei {a} Kaufpreis für eine gute Rendite?",
         "Jahresmiete = Kaufpreis × gewünschte Bruttomietrendite. Bei " + a + " heißt das: " + "; ".join(
             f"{t['rent']} im Monat für {t['label']}" for t in c["targets"])
         + ". Netto bleibt weniger, denn Leerstand, IBI, Hausgeld, Versicherung, Instandhaltung und Steuern gehen noch ab."),
        (f"Wie hoch ist die Nettomietrendite einer Wohnung für {a} in Spanien?",
         f"Bei {c['rent']} Miete im Monat ({c['gross']} brutto) sind es {c['net_res']} für Residenten, {c['net_eu']} für "
         f"Nichtresidenten aus EU und EWR und {c['net_non_eu']} für Nichtresidenten von außerhalb, die auf die volle Miete Steuern zahlen. "
         f"Gerechnet ist mit einer Bestandswohnung in Madrid ohne Hypothek, {c['ibi']} IBI im Jahr, {c['community']} Hausgeld im Monat, "
         f"5\u00a0% Leerstand und 5\u00a0% Instandhaltung."),
        (f"Wie viel Eigenkapital brauchst du für eine Immobilie für {a} in Spanien?",
         f"Ohne Hypothek sind es in Madrid mit {c['tax_madrid']} ITP und rund {c['closing']} übrigen Kaufnebenkosten insgesamt {c['upfront']}. "
         f"Auf dem Festland reicht die Summe von {c['cheapest_upfront']} {region_in(c, 'cheapest')} bis {c['dearest_upfront']} "
         f"{region_in(c, 'dearest')}, weil jede Region eine andere Grunderwerbsteuer (ITP) hat."),
        (f"Sind {c['gross']} Bruttomietrendite in Spanien gut?",
         f"Das liegt nah am spanischen Durchschnitt von rund 5,5\u00a0% brutto (Global Property Guide, 3. Quartal 2026). Nach Kosten und Steuern "
         f"bleiben bei {a} noch {c['net_res']} netto. Vergleiche Wohnungen deshalb nach der Nettomietrendite und nicht nach der Zahl "
         f"in der Anzeige."),
    ]


def autonomo_copy(c):
    r, year = c["revenue"], c["calc_year"]
    if c["kind"] == "monthly":
        title = f"{c['target']} netto als Autónomo in Spanien: nötiger Gewinn"
        h1 = f"Wie viel Gewinn brauchst du als Autónomo für {c['target']} netto? ({year})"
        answer = (f"Für {c['target']} netto im Monat brauchst du {year} als Autónomo in Madrid rund {r} Gewinn im Jahr "
                  f"({c['revenue_month']} im Monat), wenn du den regulären Beitrag zahlst. Davon gehen {c['quota']} Autónomo-Beitrag im Monat "
                  f"und {c['irpf']} IRPF im Jahr ab.")
        description = (f"Für {c['target']} netto im Monat brauchst du als Autónomo in Spanien etwa {r} Gewinn im Jahr. "
                       f"Mit Beitrag, IRPF und Tarifa plana.")
    else:
        title = f"{r} Gewinn als Autónomo: {c['net_month']} netto im Monat"
        h1 = f"{r} Gewinn als Autónomo in Spanien: {c['net_month']} netto im Monat ({year})"
        answer = (f"Von {r} Gewinn im Jahr bleiben dir {year} als Autónomo in Madrid rund {c['net_month']} netto im Monat "
                  f"({c['net_year']} im Jahr), wenn du den regulären Beitrag zahlst. Abgezogen sind {c['quota_year']} Autónomo-Beitrag "
                  f"und {c['irpf']} IRPF.")
        description = (f"Von {r} Gewinn im Jahr bleiben Autónomos in Spanien rund {c['net_month']} im Monat, nach Beitrag und IRPF. "
                       f"Beispiel Madrid, auch mit Tarifa plana.")
    return {"h1": h1, "title": title, "description": description, "answer": answer,
            "faqs": autonomo_faqs(c)}


def autonomo_faqs(c):
    r, y = c["revenue"], c["calc_year"]
    region_q = f"In welcher Region zahlen Autónomos mit {r} Gewinn am wenigsten?"
    region_a = (f"In Ceuta und Melilla, denn wer dort wohnt und verdient, zahlt nur 40\u00a0% der IRPF ({c['ceuta_net']} netto im Jahr "
                f"bei {r} Gewinn). Unter den übrigen Regionen bleibt {region_in(c, 'best')} am meisten ({c['best_net']}) und "
                f"{region_in(c, 'worst')} am wenigsten ({c['worst_net']}). Der Unterschied beträgt {c['spread']} im Jahr. "
                f"Der Autónomo-Beitrag ist überall gleich.")
    tp_a = (f"In den ersten 12 Monaten zahlst du als neuer Autónomo den ermäßigten Beitrag (tarifa plana) von 80\u00a0€ plus MEI-Zuschlag, "
            f"zusammen rund 88,65\u00a0€ im Monat. Im Jahr sind das {c['tp_ss_year']} statt {c['quota_year']}. Bei {r} Gewinn bleiben dir so "
            f"rund {c['tp_net_month']} netto im Monat statt {c['net_month']}, also {c['tp_gain_month']} mehr. Danach richtet sich der Beitrag "
            f"nach deiner Stufe.")
    if c["kind"] == "monthly":
        return [
            (f"Wie viel musst du als Autónomo in Spanien für {c['target']} netto im Monat verdienen?",
             f"Rund {r} Gewinn im Jahr ({c['revenue_month']} im Monat), also Einnahmen minus Betriebsausgaben, vor Sozialversicherung und IRPF. "
             f"Davon zahlst du {c['quota']} Autónomo-Beitrag im Monat (Stufe {c['bracket']}) und {c['irpf']} IRPF im Jahr. Gerechnet ist nach den "
             f"Regeln für {y}, für Madrid, mit regulärem Beitrag und ohne Kinder."),
            (f"Wie viel musst du für {c['target']} netto im Monat in Rechnung stellen?",
             f"Zu den {c['revenue_month']} Gewinn im Monat kommen deine Betriebsausgaben und, falls du sie berechnest, die IVA. "
             f"Bei {c['example_costs']} Ausgaben im Monat wären das zum Beispiel Rechnungen über rund {c['example_invoice']} ohne IVA. "
             f"Der Rechner geht vom Gewinn aus. Zieh deine Ausgaben also ab, bevor du deinen Betrag eingibst."),
            (f"Sind {c['target']} netto im Monat mit der Tarifa plana leichter zu erreichen?",
             f"Ja. In den ersten 12 Monaten reichen {c['tp_needed']} Gewinn im Jahr ({c['tp_needed_month']} im Monat). Das sind {c['tp_saving']} "
             f"weniger als die {r}, die du mit dem regulären Beitrag brauchst, denn du zahlst nur rund 88,65\u00a0€ im Monat (80\u00a0€ plus "
             f"MEI-Zuschlag). Ab dem 13. Monat gilt der reguläre Beitrag."),
            (f"Hängt es von der Region ab, was von {r} Gewinn bleibt?",
             "Ja. Am wenigsten zahlst du " + region_a[0].lower() + region_a[1:]),
        ]
    return [
        (f"Wie viel Steuern zahlen Autónomos in Spanien bei {r} Gewinn?",
         f"In Madrid zahlst du bei {r} Gewinn im Jahr {c['quota_year']} Autónomo-Beitrag ({c['quota']} im Monat, Stufe {c['bracket']}) und "
         f"{c['irpf']} IRPF. Zusammen sind das {c['burden']} oder {c['burden_rate']} vom Gewinn (Regeln für {y}, regulärer Beitrag, "
         f"ohne Kinder, 35 Jahre)."),
        (f"Was bleibt Autónomos von {r} Gewinn im Jahr?",
         f"Rund {c['net_year']} im Jahr oder {c['net_month']} im Monat, nach Sozialversicherung und IRPF. Gewinn heißt hier Einnahmen minus "
         f"Betriebsausgaben. Die IRPF wird auf {c['irpf_base']} berechnet: Das ist der Gewinn minus Autónomo-Beitrag und minus "
         f"{c['irpf_deduction']} Pauschale. Der persönliche Freibetrag von {c['personal_minimum']} senkt die Steuer noch etwas."),
        (f"Was ändert die Tarifa plana bei {r} Gewinn?", tp_a),
        (region_q, region_a),
    ]
