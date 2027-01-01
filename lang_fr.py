"""French copy of the site: everything a reader of /fr/ sees that is not in
templates/fr/, templates/calc-copy/fr/, static/js/*-fr.js or the data/
translations. The registry entry in build.py (LANGS) points here.

Style and terms: .claude/fr-style-guide.md.
  * STRINGS: the English text is the key; every {placeholder}, HTML tag and
    leading or trailing space stay as they are. None = not translated yet, the
    page shows the English text.
  * Counted text is {"one": "{n} actualité", "other": "{n} actualités"}, picked
    by plural(n): 0 and 1 / everything else.
"""

import re

MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
          "août", "septembre", "octobre", "novembre", "décembre"]
MONTHS_SHORT = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.",
                "août", "sept.", "oct.", "nov.", "déc."]


def plural(n):
    """Plural form of a STRINGS dict for the number n: French counts 0 as singular."""
    return "one" if n in (0, 1) else "other"


# --- Keywords -----------------------------------------------------------------
# story_keywords of data/articles_fr/*.md link a story to a guide. Write a
# keyword once, in the singular: every word of four letters or more also matches
# with -s or -x ("prix du loyer": "prix des loyers" needs its own keyword).
# Irregular plurals (-al/-aux) need their own keyword too. Abbreviations (ITP)
# and short words match as written; ' and ’ are the same.
_WORD = re.compile(r"[^\W\d_]+|[\W\d_]+")


def keyword_pattern(keyword):
    """Regex source matching a story keyword in the singular and the plural."""
    out = ""
    for part in _WORD.findall(keyword):
        if part in ("'", "’"):
            out += "['’]"
        elif part.isalpha() and len(part) > 3 and not part.isupper():
            out += re.escape(part) + ("" if part[-1] in "sxz" else "[sx]?")
        else:
            out += re.escape(part)
    return out


# --- UI strings: the English text is the key ----------------------------------
STRINGS = {
    # Brand / breadcrumbs / navigation
    "Home": "Accueil",
    "Archive": "Archives",
    # 404 page (swapped in by its script under /<lang>/)
    "Page not found — Spanified": "Page introuvable | Spanified",
    "Not found": "Introuvable",
    "Lost in Spain?": "Vous cherchez votre chemin\u00a0?",
    "This page doesn't exist (anymore).": "Cette page n’existe pas (ou plus).",
    "Here's the way back": "Par ici pour revenir",
    "Today's digest": "L’édition du jour",
    "Page {n}": "Page {n}",
    "Spain Daily Digest": "L’Espagne au quotidien",
    # Category display names (slug.capitalize() is the key)
    "Property": "Immobilier",
    "Housing": "Logement",
    "Economy": "Économie",
    "Politics": "Politique",
    "Work": "Travail",
    "Visa": "Visas",
    "Health": "Santé",
    "Migration": "Immigration",
    "Taxes": "Impôts",
    "Events": "Événements",
    "Culture": "Culture",
    "Science & nature": "Sciences et nature",
    "Around Spain": "À travers l’Espagne",
    "regional": "régions",
    "News": "Actualités",
    # Digest meta (digest_meta_title / digest_meta_description)
    "Spain News in English": "Actualités Espagne",
    "Spain News in English, {day}": "Actualités Espagne, {day}",
    "Spain News {day}": "Actualités Espagne, {day}",
    "Spain News {day}, {year} | Spain Daily Digest": "Actualités du {day} {year} | L’Espagne au quotidien",
    "Spain news, {date}: {title}": "Espagne, {date}\u00a0: {title}",
    "; plus {n} more stories": {"one": "\u00a0; et {n} autre info", "other": "\u00a0; et {n} autres infos"},
    "Spain Daily Digest for {date} — the day's top news from Spain, summarized in English.": "«\u00a0L’Espagne au quotidien\u00a0», {date}\u00a0: l’essentiel de l’actualité espagnole du jour, résumé en français.",
    # digest.html
    "Spain Daily Digest for {date} — the day's top stories from Spain, summarized in English.": "«\u00a0L’Espagne au quotidien\u00a0», {date}\u00a0: les grands sujets du jour en Espagne, résumés en français.",
    "Spain Daily Digest:": "L’Espagne au quotidien\u00a0:",
    "Edited by": "Rédaction\u00a0:",
    "{n} story": "{n} actualité",
    "{n} stories": {"one": "{n} actualité", "other": "{n} actualités"},
    "◆ IMPORTANT": "◆ IMPORTANT",
    "Explainer:": "Pour comprendre\u00a0:",
    "Calculator:": "Simulateur\u00a0:",
    "More news on this topic:": "Sur le même sujet\u00a0:",
    "Sunday shopping reminder": "Courses du dimanche",
    "Mercadona is closed tomorrow": "Demain, Mercadona est fermé",
    "Most supermarkets in Spain shut on Sundays. If the fridge is looking empty, shop today.": "En Espagne, la plupart des supermarchés ferment le dimanche. Si le frigo est vide, faites vos courses aujourd’hui.",
    "Mercadona is closed today": "Aujourd’hui, Mercadona est fermé",
    "Corner shops, petrol-station stores and some city-centre supermarkets stay open.": "Les épiceries de quartier, les boutiques des stations-service et quelques supermarchés du centre-ville restent ouverts.",
    "Enjoyed this digest? Share it with a friend.": "Cette édition vous a plu\u00a0? Envoyez-la à un proche.",
    "Tools and guides for today's news": "Simulateurs et guides sur les sujets du jour",
    "This digest is based on real news, created with the help of AI and reviewed by a human.": "Cette édition s’appuie sur de vraies informations. Les résumés sont préparés avec l’aide de l’IA et relus par un humain.",
    "More digests": "Autres éditions",
    "Copied!": "Copié\u00a0!",
    # Share (partials/share.html, attach_share)
    "Share:": "Partager\u00a0:",
    "Share on {network}": "Partager sur {network}",
    "Copy link": "Copier le lien",
    "Copy": "Copier",
    "{headline} — Spain Daily Digest": "{headline} | L’Espagne au quotidien",
    "{title} — via Spanified": "{title} | Spanified",
    # Subscribe CTA card (partials/cta-form-card.html)
    "Free · Every morning · 5-minute read": "Gratuit · Chaque matin · 5 minutes",
    "Spain's top news, in English, every morning": "L’essentiel de l’actualité espagnole, en français, chaque matin",
    "One short email a day — what happened in Spain and why it matters. Free, no spam, unsubscribe anytime.": "Un e-mail court par jour\u00a0: ce qui s’est passé en Espagne et pourquoi c’est important. Gratuit et sans spam.",
    "Join 1,000+ email subscribers · cancel anytime": "Un e-mail par jour · désinscription à tout moment",
    "Subscribe free": "S’abonner gratuitement",
    # Hub cards (hub_card, partials/hub-cards.html)
    "Calculator": "Simulateur",
    "Guide": "Guide",
    "Net Salary Calculator": "Simulateur de salaire net",
    "Your payslip after IRPF and Social Security, and the Renta refund.": "Votre net après cotisations et impôt sur le revenu (IRPF), et le remboursement de la Renta.",
    "Autónomo Tax Calculator": "Simulateur autónomo",
    "Social security quota and IRPF for the self-employed.": "Cotisation et impôt sur le revenu (IRPF) des travailleurs indépendants.",
    "Property Buying Cost Calculator": "Simulateur de frais d’achat",
    "ITP, IVA/IGIC, AJD, notary and registry fees by region.": "Droits de mutation (ITP), IVA ou IGIC, droit de timbre (AJD), notaire et registre foncier, par région.",
    "Rental Yield Calculator": "Simulateur de rendement locatif",
    "Net yield, cash flow and IRR with resident and non-resident taxes.": "Rendement net, cash-flow et TRI après impôts, pour les résidents et les non-résidents.",
    "Electricity Bill Calculator": "Simulateur de facture d’électricité",
    "PVPC and tariff comparison for your monthly bill.": "Votre facture du mois, avec le tarif réglementé (PVPC) et d’autres offres en comparaison.",
    "A {n}-minute read": {"one": "{n} minute de lecture", "other": "{n} minutes de lecture"},
    # archive.html
    "Spanish News in English: Daily Archive — Spain Daily": "Actualités d’Espagne en français\u00a0: les archives",
    " — Page {n}": " – page {n}",
    "Browse every Spain Daily edition: Spanish news in English, summarized each day from the Spanish press.": "Toutes les éditions de «\u00a0L’Espagne au quotidien\u00a0»\u00a0: l’actualité espagnole résumée chaque jour en français, d’après la presse du pays.",
    " Page {n}.": " Page {n}.",
    "Spain Daily archive": "Archives de la newsletter «\u00a0L’Espagne au quotidien\u00a0»",
    " — page {n}": " – page {n}",
    "Every edition of the Spain Daily digest.": "Toutes les éditions de la newsletter «\u00a0L’Espagne au quotidien\u00a0».",
    "Latest": "Nouveau",
    "{n} news": {"one": "{n} info", "other": "{n} infos"},
    "No digests yet. Check back soon.": "Pas encore d’édition. Revenez bientôt.",
    "« First": "«\u00a0Début",
    "← Prev": "← Préc.",
    "Next →": "Suiv. →",
    # category.html
    "{name} News in Spain, in English — Spanified": "{name} en Espagne\u00a0: actualités en français | Spanified",
    "{name} news in Spain": "{name} en Espagne\u00a0: actualités",
    "{n} news · newest first · updated every morning": {"one": "{n} info · mise à jour chaque matin", "other": "{n} infos · les plus récentes d’abord · mise à jour chaque matin"},
    "Get {name} news in your inbox every morning →": "Recevez les infos «\u00a0{name}\u00a0» chaque matin par e-mail →",
    "{name} in Spain: calculators and guides": "{name} en Espagne\u00a0: simulateurs et guides",
    "→ Read the full digest": "→ Lire toute l’édition",
    # Articles (article.html, articles.html, article_toc_html, load_articles)
    "Articles": "Guides",
    "Articles — Spanified": "Vivre en Espagne\u00a0: guides impôts, logement et quotidien",
    "Spanified articles — practical guides to living in Spain: electricity, taxes, visas, property and everyday life.": "Des guides pour vivre en Espagne\u00a0: électricité, impôts, statut d’autónomo, achat immobilier, crise du logement, élections. Concrets et clairs.",
    "Spanified articles": "Guides pour vivre en Espagne",
    "Practical guides to living in Spain — learned by doing.": "Du concret pour la vie en Espagne, appris sur le terrain.",
    "No articles yet. Check back soon.": "Pas encore de guide. Revenez bientôt.",
    "{n} min read": {"one": "{n}\u00a0min de lecture", "other": "{n}\u00a0min de lecture"},
    "By": "Par",
    "Dmytro Shvechikov": "Dmytro Shvechikov",
    "Founder and Editor": "Fondateur et rédacteur",
    "In this guide": "Dans ce guide",
    "Frequently asked questions": "Questions fréquentes",
    "Key takeaway": "À retenir",
    "Good to know": "Bon à savoir",
    "Related calculators and guides": "Simulateurs et guides sur ce sujet",
    "Found this useful? Share it with a friend.": "Ce guide vous a servi\u00a0? Envoyez-le à un proche.",
    "Written from first-hand experience in Spain and reviewed by a human.": "Écrit d’après une expérience vécue en Espagne et relu par un humain.",
    # Home page (index.html). Adapted for the French edition: the digest is in
    # French, so "in English" claims do not carry over, and neither do
    # subscriber counts (the French list starts from zero).
    "Spain Daily: Spanish News in English | Spanified": "Actualités Espagne en français | L’Espagne au quotidien",
    "Spanish news in English, every morning: Spain Daily sums up Spain's top stories on rents, taxes, visas and jobs. Read online or by email. Free.": "L’actualité espagnole en français, chaque matin\u00a0: logement, impôts, visas, travail. À lire en ligne ou à recevoir gratuitement par e-mail.",
    "Spain Daily": "L’Espagne au quotidien",
    "Spanified Spain Daily": "Spanified\u00a0: L’Espagne au quotidien",
    "Spain Daily newsletter": "Newsletter «\u00a0L’Espagne au quotidien\u00a0»",
    "Spanified: Spain Daily, a free morning newsletter with Spain's top news in plain English, plus calculators, quizzes and guides for life in Spain.": "Spanified\u00a0: «\u00a0L’Espagne au quotidien\u00a0», la newsletter gratuite qui résume chaque matin l’actualité espagnole en français, avec des simulateurs, des quiz et des guides pour vivre en Espagne.",
    "Free daily newsletter with Spain's top news in plain English, a 5-minute read.": "Newsletter quotidienne et gratuite en français\u00a0: l’essentiel de l’actualité espagnole en 5 minutes de lecture.",
    "Spain Daily digest": "L’Espagne au quotidien",
    "Spanish news in English: Spain Daily, every morning": "L’actualité de l’Espagne en français, chaque matin",
    "Spain Daily by": "La newsletter «\u00a0L’Espagne au quotidien\u00a0» de",
    " is a daily digest of Spanish newspapers in English: your 5-minute catch-up on what's happening in Spain.": " résume chaque jour en français ce que publient les journaux espagnols. En cinq minutes, vous savez ce qui se passe en Espagne.",
    "Get Spain Daily by email": "S’abonner gratuitement",
    "Read today's edition": "Lire l’édition du jour",
    "Free. One email around 08:00 Madrid time, seven days a week. Join 1,000+ email subscribers, cancel anytime.": "Gratuit. Un e-mail par jour, vers 8\u00a0h (heure de Madrid), week-end compris. Désinscription à tout moment.",
    "Read the full edition: {date}": "Lire toute l’édition\u00a0: {date}",
    "Browse past editions": "Éditions précédentes",
    "How Spain Daily works": "Comment fonctionne «\u00a0L’Espagne au quotidien\u00a0»",
    "Spanish news sources": "sources espagnoles",
    "El País, El Mundo and 9 more": "El País, El Mundo et 9 autres",
    "email in English": "e-mail en français",
    "Around 08:00 Madrid time, every day": "Tous les jours vers 8\u00a0h, heure de Madrid",
    "minutes to read": "minutes de lecture",
    "And you're up to speed on Spain": "Et vous êtes au courant",
    "About Spain Daily": "À propos de cette newsletter",
    "What is Spain Daily?": "«\u00a0L’Espagne au quotidien\u00a0», c’est quoi\u00a0?",
    "Spain moves fast. Every morning we read the Spanish press cover to cover and hand you only the news that affects your life.": "En Espagne, tout change vite. Chaque matin, nous lisons la presse espagnole de la première à la dernière page et nous gardons seulement ce qui touche votre vie.",
    "What you get": "Ce que vous recevez",
    "A daily Spain news digest: short summaries in plain English, zero clickbait.": "Une édition par jour, avec des résumés courts et clairs, sans titres racoleurs.",
    "What it covers": "Les sujets",
    "Rents, taxes, visas, jobs and the other stories that change daily life here.": "Loyers, impôts, visas, travail et tout ce qui change la vie de tous les jours ici.",
    "Who it's for": "Pour qui",
    "People who live in Spain, are planning the move or are watching from afar.": "Pour ceux qui vivent en Espagne, préparent leur départ ou suivent le pays de loin.",
    "Spanish newspapers in English: what we read": "La presse espagnole en français\u00a0: ce que nous lisons",
    "Spain Daily is a newsletter, not a newspaper. We do not report the news ourselves: every day we aggregate the Spanish press, translate and summarize the stories in English, and link each one to its source.": "«\u00a0L’Espagne au quotidien\u00a0» est une newsletter, pas un journal. Nous ne faisons pas d’enquêtes\u00a0: chaque jour, nous parcourons la presse espagnole, nous résumons les infos en français et nous donnons le lien vers chaque source.",
    "Sources": "Sources",
    "agency": "agence",
    "International news makes the cut only when it directly affects Spain. It is": "L’international n’y figure que s’il touche directement l’Espagne. Vous lisez",
    "Spanish news in English": "l’actualité espagnole en français",
    ", built for the English-language reader who wants the Spanish press without reading it in Spanish.": ", sans devoir éplucher vous-même les journaux en espagnol.",
    "How Spain Daily is made": "Comment est faite «\u00a0L’Espagne au quotidien\u00a0»",
    "How it works": "Comment ça marche",
    "We aggregate the Spanish press": "Nous parcourons la presse espagnole",
    "National dailies, wires and regional titles. We pick what affects your life: rents, taxes, visas, jobs.": "Quotidiens nationaux, agences et presse régionale. Nous choisissons ce qui touche votre vie\u00a0: loyers, impôts, visas, travail.",
    "We summarize in plain English": "Nous résumons simplement",
    "Short factual briefs with links to the sources, AI-assisted and checked by": "Des textes courts et factuels, avec les liens vers les sources. L’IA aide à résumer et traduit en français. Les résumés sont vérifiés par",
    "the editor": "le rédacteur",
    " before every send.": " avant chaque envoi.",
    "You read it in 5 minutes": "Vous lisez en 5 minutes",
    "In your inbox around 08:00 Madrid time, seven days a week.": "Dans votre boîte mail vers 8\u00a0h (heure de Madrid), sept jours sur sept.",
    "Who makes the digest": "Qui prépare les éditions",
    "Founder and editor, based in Spain": "Fondateur et rédacteur, vit en Espagne",
    "Dmytro shapes each edition himself: he checks every AI-written summary against the original reporting and cuts anything that falls short.": "Dmytro compose lui-même chaque édition\u00a0: il compare chaque résumé de l’IA à l’article d’origine et retire ce qui n’est pas à la hauteur.",
    "Meet the editor": "En savoir plus sur Dmytro",
    "editions": {"one": "édition", "other": "éditions"},
    "since {date}": "depuis le {date}",
    "News by topic": "Actualités par thème",
    "Latest news by topic": "Les dernières infos par thème",
    "Interactive tools and quizzes": "Simulateurs et quiz",
    "More from Spanified": "Aussi sur Spanified",
    "Practical calculators, quick quizzes and guides for life in Spain. Free, no sign-up.": "Des simulateurs, des quiz rapides et des guides pour vivre en Espagne. Gratuits et sans inscription.",
    "Calculators for life in Spain": "Simulateurs pour la vie en Espagne",
    "Taxes, property and bills worked out in plain English.": "Impôts, immobilier, électricité\u00a0: les calculs, expliqués clairement.",
    "Open calculator": "Ouvrir le simulateur",
    "Quizzes, two minutes each": "Des quiz de deux minutes",
    "{title} quiz cover": "Image du quiz «\u00a0{title}\u00a0»",
    "Take the quiz": "Jouer au quiz",
    "Latest articles": "Derniers guides",
    "Practical guides to living in Spain — learned by doing, written in plain English.": "Du concret pour la vie en Espagne, appris sur le terrain et expliqué simplement.",
    "Read the article": "Lire le guide",
    "All articles": "Tous les guides",
    "Questions": "Questions",
    "Questions, answered": "Vos questions, nos réponses",
    "The short version of what readers ask us most. Anything else?": "Les questions les plus courantes, en version courte. Il vous en reste une\u00a0?",
    "Write to us": "Écrivez-nous",
    "Subscribe": "S’abonner",
    "Start tomorrow morning with Spain Daily": "Dès demain matin, l’Espagne en cinq minutes",
    "Join 1,000+ email subscribers. Free, one email a day, cancel anytime.": "Gratuit, un e-mail par jour, désinscription à tout moment.",

    # Latest-edition preview on /fr/subscribe
    # (partials/latest-edition-preview.html).
    "The latest edition, as it arrived in readers' inboxes": "Voici la dernière édition",
    "And {n} more stories.": {"one": "Et {n} autre info.", "other": "Et {n} autres infos."},
    "Read this edition in full": "Lire toute l’édition",

    # Site header (partials/header.html)
    "Spanified home": "Spanified\u00a0: page d’accueil",
    "Spain news in plain English": "L’actualité espagnole en français",
    "Show menu": "Ouvrir le menu",
    "Hide menu": "Fermer le menu",
    "Calculators": "Simulateurs",
    "Quizzes": "Quiz",
    "Real or AI? — Spain news": "Vraie info ou IA\u00a0? L’actu d’Espagne",
    "Real Law or Myth? — Spanish law": "Vraie loi ou invention\u00a0? Lois d’Espagne",
    "About": "À propos",
    "Contact": "Contact",

    # Shared partials: breadcrumbs, language switcher, feed link, subscribe form, cookie banner.
    "Breadcrumb": "Fil d’Ariane",
    "Editor": "Rédacteur",
    "Confirm": "Confirmation",
    "Success": "Inscription confirmée",
    "Unsubscribe": "Désinscription",
    "Language": "Langue",
    "Email address": "Adresse e-mail",
    "you@example.com": "vous@example.com",
    "I agree to receive Spain Daily and accept the <a href=\"{privacy}\">data privacy statement</a> and <a href=\"{terms}\">Terms of Use</a>.": "J’accepte de recevoir «\u00a0L’Espagne au quotidien\u00a0» par e-mail, ainsi que la <a href=\"{privacy}\">politique de confidentialité</a> et les <a href=\"{terms}\">conditions d’utilisation</a>.",
    "Leave this field empty": "Laissez ce champ vide",
    "Cookie choice": "Choix des cookies",
    "We’d like to use cookies for analytics and ad measurement, ours and our partners’.": "Nous aimerions utiliser des cookies, les nôtres et ceux de nos partenaires, pour les statistiques et la mesure de nos publicités.",
    "Cookie policy": "Politique de cookies",
    "<strong>Necessary</strong> — always on: calculator and quiz state, your cookie choice, bot check on forms.": "<strong>Nécessaires</strong>\u00a0: toujours actifs. Données des simulateurs et des quiz, votre choix de cookies, contrôle anti-robots des formulaires.",
    "<strong>Analytics</strong> — Google Analytics counts visits and popular pages.": "<strong>Statistiques</strong>\u00a0: Google Analytics compte les visites et les pages les plus lues.",
    "<strong>Marketing</strong> — Meta Pixel measures sign-ups from our Facebook and Instagram ads.": "<strong>Marketing</strong>\u00a0: le pixel Meta mesure les inscriptions venues de nos publicités sur Facebook et Instagram.",
    "Reject": "Refuser",
    "Accept": "Accepter",
    "Settings": "Réglages",
    "Save choices": "Enregistrer",

    # OG image cards (og_images.py).
    "SPAIN DAILY": "L’ESPAGNE AU QUOTIDIEN",
    "GUIDE": "GUIDE",
    "CALCULATOR": "SIMULATEUR",
    "5-minute read": "5 minutes de lecture",
    "{n}-minute read": {"one": "{n} minute de lecture", "other": "{n} minutes de lecture"},
    "Every morning": "Chaque matin",
    "Spain's top news, in English.": "L’essentiel de l’Espagne, en français.",

    # --- Quizzes ---
    # Home page quiz block
    "Real stories from Spain, mixed with inventions. Can you tell which is which?": "De vraies histoires d’Espagne, mêlées à des inventions. À vous de faire le tri.",
    "Take the quiz: {title}": "Jouer au quiz\u00a0: {title}",
    # Quiz pages (quiz.html, quiz-result.html, quiz-success.html, quiz-subscribed.html)
    "Quiz": "Quiz",
    "Spanified quiz": "Quiz Spanified",
    "Some of these really happened in Spain. The rest we made up. Can you guess which is which?": "Certaines de ces histoires sont vraiment arrivées en Espagne. Nous avons inventé les autres. Saurez-vous les reconnaître\u00a0?",
    "Try the first one. Real or fake?": "Essayez avec la première\u00a0: vraie ou fausse\u00a0?",
    "Start the quiz": "Commencer le quiz",
    "2 minutes · 10 questions · no email needed to play": "2 minutes · 10 questions · sans e-mail",
    "Your answers": "Vos réponses",
    "Your persona is sealed": "Votre profil est encore secret",
    "Open it with your email": "Découvrez-le avec votre e-mail",
    "Confirm the link we send you and your persona opens right away. You also get Spain's top news in English every morning, free.": "Cliquez sur le lien que nous vous envoyons et votre profil s’affiche aussitôt. Vous recevrez aussi chaque matin, gratuitement, l’essentiel de l’actualité espagnole en français.",
    "Reveal my persona": "Voir mon profil",
    "{n} daily editions · free · unsubscribe anytime": {"one": "{n} édition parue · gratuit · désinscription à tout moment", "other": "{n} éditions parues · gratuit · désinscription à tout moment"},
    "No thanks, just show my result": "Non merci, juste mon résultat",
    "Your persona": "Votre profil",
    "Think a friend would score higher? Send it.": "Quelqu’un ferait mieux que vous\u00a0? Envoyez-lui le quiz.",
    "Spain's news, in plain English": "L’actualité espagnole en français",
    "One sharp email every morning. Free, unsubscribe anytime.": "Un e-mail court et clair chaque matin. Gratuit, désinscription à tout moment.",
    "↺ Retake the quiz": "↺ Refaire le quiz",
    "Try the other quiz: {title}": "Essayez l’autre quiz\u00a0: {title}",
    "Try the other quiz": "Essayez l’autre quiz",
    "Play now →": "Jouer →",
    "Take the quiz yourself": "Faites le quiz à votre tour",
    "Share your result": "Partagez votre résultat",
    "Your friend scored <strong>{score}/10</strong> — {title}": "Score à battre\u00a0: <strong>{score}/10</strong>. Profil\u00a0: {title}",
    "{result} — {quiz} — Spanified": "{result} | {quiz}",
    "{result} — {quiz}": "{result} | {quiz}",
    "Can you beat {score}/10? Take the quiz": "Plus de {score}/10\u00a0? Jouez au quiz",
    "Subscribed — your quiz result — Spanified": "Inscription confirmée\u00a0: votre résultat au quiz | Spanified",
    "You're subscribed — see your {title} quiz result.": "Votre inscription est confirmée. Voici votre résultat au quiz «\u00a0{title}\u00a0».",
    "Email confirmed. Spain Daily arrives tomorrow morning.": "E-mail confirmé. «\u00a0L’Espagne au quotidien\u00a0» arrive demain matin.",
    "{title} quiz result": "Résultat du quiz «\u00a0{title}\u00a0»",
    "Can't wait until tomorrow?": "Envie de lire sans attendre demain\u00a0?",
    "Read the latest digest": "Lire la dernière édition",
    "Your result is on another device": "Votre résultat est sur un autre appareil",
    "Your result lives on the device and browser where you took the quiz. Open this page from there, or retake the quiz here. It takes 2 minutes and needs no email.": "Votre résultat est enregistré sur l’appareil et dans le navigateur où vous avez fait le quiz. Ouvrez cette page là-bas ou refaites le quiz ici\u00a0: 2 minutes, sans e-mail.",
    "Retake the quiz": "Refaire le quiz",
    "Quiz signup received — Spanified": "Inscription par le quiz bien reçue | Spanified",
    "Quiz signup received. Confirm your email to reveal your result.": "Votre inscription est bien arrivée. Confirmez votre adresse e-mail pour voir votre résultat.",
    "Check your inbox": "Regardez vos e-mails",
    "One click left": "Plus qu’un clic",
    "You're subscribing to <strong>Spain Daily</strong> — one free email every morning. Click the confirmation link in your email — your quiz result will open right after.": "Vous vous abonnez à <strong>«\u00a0L’Espagne au quotidien\u00a0»</strong>, un e-mail gratuit chaque matin. Cliquez sur le lien de confirmation dans l’e-mail et votre résultat s’ouvre juste après.",
    "<strong>Open the email</strong> from Spain Daily (arrives within a minute)": "<strong>Ouvrez l’e-mail</strong> envoyé par «\u00a0L’Espagne au quotidien\u00a0» (il arrive en moins d’une minute)",
    "<strong>Click the confirmation link</strong> inside": "<strong>Cliquez sur le lien de confirmation</strong> dans l’e-mail",
    "<strong>Your quiz result opens</strong> — persona, score breakdown and shareable badge": "<strong>Votre résultat s’ouvre</strong>\u00a0: votre profil, vos points et une image à partager",
    "Until you click that link, you're <strong>not</strong> subscribed yet — your result stays locked.": "Tant que vous n’avez pas cliqué sur ce lien, votre inscription <strong>n’est pas</strong> confirmée et votre résultat reste caché.",
    "Can't find the email?": "Vous ne trouvez pas l’e-mail\u00a0?",
    "Check your <strong>Spam</strong> and <strong>Promotions</strong> tabs — it often lands there.": "Regardez dans les dossiers <strong>Spam</strong> et <strong>Promotions</strong>\u00a0: il y atterrit souvent.",
    "If you find it, mark it as <strong>not spam</strong> or move it to your inbox.": "S’il y est, marquez-le comme <strong>non-spam</strong> ou déplacez-le dans votre boîte de réception.",
    "Wrong address?": "Une erreur dans l’adresse\u00a0?",
    "{title} — Spanified": "{title}",
    "{title} — 10 questions, 2 minutes, half of it really happened in Spain. Take the quiz:": "{title}\u00a0: 10 questions, 2 minutes, et la moitié est vraiment arrivée en Espagne. Faites le quiz\u00a0:",

    # --- Calculators ---
    # Breadcrumbs of the amount pages
    "{amount} per month": "{amount} par mois",
    "Take home {amount} a month": "{amount} net par mois",
    # OG cards (CALCULATOR_OG and the amount pages)
    "IRPF, Social Security & Renta, by region": "IRPF, cotisations et Renta, par région",
    "Cuota, IRPF & take-home pay, by region": "Cotisation, IRPF et net, par région",
    "ITP, IVA/IGIC & AJD, by region": "ITP, IVA/IGIC et AJD, par région",
    "Net yield after costs & tax": "Rendement net après charges et impôt",
    "PVPC vs fixed-price tariffs": "PVPC ou tarif à prix fixe",
    "{net} net a year  •  {rate} effective rate": "{net} net par an  •  {rate} de prélèvements",
    "Cuota {quota} a month  •  {rate} total burden": "Cotisation {quota} par mois  •  {rate} de prélèvements",
    "{gross} gross  •  {net} net yield": "{gross} brut  •  {net} net",
    # Breadcrumbs and share texts (render_calculators)
    "Net Salary": "Salaire net",
    "Autónomo Tax": "Impôts d’autónomo",
    "Property Buying Cost": "Frais d’achat",
    "Rental Yield": "Rendement locatif",
    "Electricity Bill": "Facture d’électricité",
    "Spain Net Salary Calculator — payslip, IRPF and Renta refund by region — Spanified": "Salaire net en Espagne\u00a0: fiche de paie, IRPF et Renta par région | Spanified",
    "Autónomo Tax Calculator — Spain self-employed taxes — Spanified": "Simulateur autónomo\u00a0: impôts et cotisations des indépendants en Espagne | Spanified",
    "Spain Property Buying Cost Calculator — ITP, IVA/IGIC & AJD by region — Spanified": "Frais d’achat immobilier en Espagne\u00a0: ITP, IVA/IGIC et AJD par région | Spanified",
    "Spain Rental Yield Calculator — net yield after tax — Spanified": "Rendement locatif en Espagne\u00a0: le net après impôt | Spanified",
    "Spain Electricity Bill Calculator — PVPC & Tariff Comparison — Spanified": "Facture d’électricité en Espagne\u00a0: PVPC et tarifs comparés | Spanified",
    # Shared by the calculator templates
    "Frequently Asked Questions": "Questions fréquentes",
    "More Spain calculators": "Autres simulateurs pour l’Espagne",
    " — your payslip after IRPF and Social Security, the Renta refund and every region compared.": " – votre salaire après cotisations et IRPF, le remboursement de la Renta et la comparaison entre régions.",
    " — social security quota and IRPF if you are self-employed.": " – cotisation et IRPF si vous êtes à votre compte.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region, before you buy.": " – ITP, IVA ou IGIC, AJD, notaire et registre foncier par région, avant d’acheter.",
    " — net yield, cash-on-cash and IRR of a Spanish rental, with resident and non-resident taxes.": " – rendement net, cash-on-cash et TRI d’une location en Espagne, avec les impôts des résidents et des non-résidents.",
    "Calculation Error:": "Erreur de calcul\u00a0:",
    "Please check your inputs or contact support if the problem persists.": "Vérifiez vos données. Si l’erreur persiste, écrivez-nous.",
    # calculator-electricity.html
    "Spain Electricity Bill Calculator": "Simulateur de facture d’électricité en Espagne",
    "Monthly electricity bill + supplier comparison — contracted power, kWh, taxes and VAT, in English.": "Estimez votre facture d’électricité du mois en Espagne à partir de la puissance, des kWh, des taxes et de l’IVA, puis comparez les fournisseurs.",
    "Consumption": "Consommation",
    "Billing period": "Période facturée",
    "Length of the bill you are modelling. Most Spanish bills cover 30 days (some meters bill bimonthly — use 60 then).": "Nombre de jours couverts par la facture. En Espagne, c’est le plus souvent 30. Avec certains compteurs, la facture arrive tous les deux mois\u00a0: mettez alors 60.",
    "days ·": "jours ·",
    "Contracted power": "Puissance",
    "Your contracted capacity in kW (potencia contratada). You pay the capacity charge for it every day — see the supplier cards for the €/kW/day rate. Typical flats: 3.45–5.75 kW.": "Votre puissance souscrite en kW (potencia contratada). Vous payez chaque jour le terme de puissance\u00a0; son prix en\u00a0€/kW/jour figure chez chaque fournisseur. Pour un appartement, comptez en général de 3,45 à 5,75\u00a0kW.",
    "Total kWh used during the billing period on a flat (fv) tariff. Check the number on your bill — it is the 'energía consumida' figure.": "Tous les kWh consommés pendant la période avec un tarif unique. Sur votre facture, c’est le chiffre «\u00a0energía consumida\u00a0».",
    "kWh / period ·": "kWh / période ·",
    "kW ·": "kW ·",
    "kWh ·": "kWh ·",
    "kWh": "kWh",
    "Subtotal": "Sous-total",
    "Total": "Total",
    "Punta (peak)": "Pleines (punta)",
    "kWh consumed during peak hours (typically weekdays 10:00–14:00 and 18:00–22:00). The most expensive period on time-of-use tariffs.": "kWh consommés en heures pleines (en général du lundi au vendredi, de 10\u00a0h à 14\u00a0h et de 18\u00a0h à 22\u00a0h). C’est la période la plus chère des tarifs horaires.",
    "Llano (shoulder)": "Interm. (llano)",
    "kWh consumed during shoulder hours — usually early morning and midday, priced between punta and valle.": "kWh consommés en heures intermédiaires, en général tôt le matin et en milieu de journée. Le prix se situe entre punta et valle.",
    "Valle (off-peak)": "Creuses (valle)",
    "kWh consumed during off-peak hours — nights and weekends. The cheapest period; shift laundry, dishwasher and EV charging here.": "kWh consommés la nuit et le week-end. C’est la période la moins chère\u00a0: gardez-la pour la lessive, le lave-vaisselle et la recharge de la voiture.",
    "Total consumption:": "Consommation totale\u00a0:",
    "Lowest estimated bill": "Facture la plus basse",
    "Suppliers": "Fournisseurs",
    "+ Add supplier (up to 5)": "+ Ajouter un fournisseur (5 max.)",
    "Default rates are illustrative figures based on typical Spanish market offers — always check the current tariff sheet (hoja de información) before switching supplier.": "Les prix affichés au départ sont indicatifs, d’après des offres courantes en Espagne. Avant de changer de fournisseur, vérifiez toujours la fiche tarifaire à jour (hoja de información).",
    "Supplier comparison": "Comparaison des fournisseurs",
    "Supplier": "Fournisseur",
    "Power": "Puissance",
    "Energy": "Énergie",
    "Tax (5.11%)": "Taxe (5,11\u00a0%)",
    "VAT": "IVA",
    "Saving": "Économie",
    "Bill breakdown": "Détail de la facture",
    "Results are estimates for educational purposes. Regulated charges (electricity tax, network access, metering) change over time and your actual bill may differ.": "Ces résultats sont des estimations, à titre indicatif. Les postes réglementés (taxe sur l’électricité, accès au réseau, compteur) évoluent, et votre vraie facture peut être différente.",
    "Paying too much for electricity? Share this calculator.": "Quelqu’un autour de vous paie son électricité trop cher\u00a0? Partagez ce simulateur.",
    # "More Spain calculators" lists (the English keys start with " — ")
    " — ITP, IVA, AJD, notary and registry fees by region.": " – ITP, IVA, AJD, notaire et registre foncier par région.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region.": " – ITP, IVA ou IGIC, AJD, notaire et registre foncier par région.",
    " — compare with a payslip: IRPF, Social Security and the Renta refund.": " – pour comparer avec un emploi salarié\u00a0: IRPF, cotisations et remboursement de la Renta.",
    " — compare your salary with working as self-employed: quota and IRPF.": " – comparez votre salaire avec le statut d’autónomo\u00a0: cotisation et IRPF.",
    " — estimate the monthly bill and compare tariffs, useful for the running costs of a rental.": " – estimez la facture du mois et comparez les tarifs, pratique pour les charges d’une location.",
    " — estimate the monthly bill and compare tariffs.": " – estimez la facture du mois et comparez les tarifs.",
    " — estimate your monthly bill and compare tariffs.": " – estimez votre facture du mois et comparez les tarifs.",
    " — net yield, cash flow and IRR of a rental flat after tax.": " – rendement net, cash-flow et TRI d’un appartement loué, après impôt.",
    " — quota and IRPF if you are self-employed.": " – cotisation et IRPF si vous êtes à votre compte.",
    " — social security quota and IRPF if you are self-employed, or run your lets as a business.": " – cotisation et IRPF si vous êtes à votre compte ou si la location est votre activité.",
    " — what changes if you go freelance: Social Security brackets, form 130, IVA and deductions.": " – ce qui change quand on se met à son compte\u00a0: tranches de cotisation, modelo 130, IVA et déductions.",
    " — your own region, age, family and months as autónomo.": " – avec votre région, votre âge, votre famille et votre ancienneté comme autónomo.",
    " — your own region, family, flexible pay and the Beckham law.": " – avec votre région, votre famille, vos avantages salariaux et la loi Beckham.",
    " — your own rent, mortgage, tax status, cash-on-cash and IRR.": " – avec votre loyer, votre prêt et votre statut fiscal, plus le cash-on-cash et le TRI.",
    " — your payslip after IRPF and Social Security, every region compared.": " – votre salaire après cotisations et IRPF, dans toutes les régions.",
    "Autónomo taxes in Spain: the complete guide": "Autónomo en Espagne\u00a0: le guide complet des impôts",
    # Region names (the <option> labels; build.py parses the English ones)
    "Andalusia": "Andalousie",
    "Aragon": "Aragon",
    "Asturias": "Asturies",
    "Balearic Islands": "Baléares",
    "Basque Country": "Pays basque",
    "Canary Islands": "Canaries",
    "Cantabria": "Cantabrie",
    "Castilla and Leon": "Castille-et-León",
    "Castilla-La Mancha": "Castille-La Manche",
    "Catalonia": "Catalogne",
    "Ceuta": "Ceuta",
    "Extremadura": "Estrémadure",
    "Galicia": "Galice",
    "La Rioja": "La Rioja",
    "Madrid": "Madrid",
    "Melilla": "Melilla",
    "Murcia": "Murcie",
    "Navarre": "Navarre",
    "Valencian Community": "Communauté valencienne",
    # Shared calculator UI
    "Item": "Poste",
    "Amount": "Montant",
    "Per month": "Par mois",
    "Per year": "Par an",
    "Region": "Région",
    "Parameters": "Vos données",
    "Property type": "Type de logement",
    "Reset to defaults": "Réinitialiser",
    "Personalise this calculation": "Calculer avec vos chiffres",
    "Personalise it in the Spain salary calculator": "Calculer avec vos chiffres",
    "Spain Salary Calculator": "Simulateur de salaire net en Espagne",
    "Versus Madrid": "Écart avec Madrid",
    "reference": "référence",
    "Lower": "En dessous",
    "Higher": "Au-dessus",
    "Lower price": "Moins cher",
    "Higher price": "Plus cher",
    "Net a month": "Net par mois",
    "Net a year": "Net par an",
    "month": "mois",
    "months": "mois",
    "years": "ans",
    "yr": "an",
    "a month": "par mois",
    "a year": "par an",
    "{amount} a month": "{amount} par mois",
    "€/mo": "€/mois",
    "€/yr": "€/an",
    "%/yr": "%/an",
    "€ / yr ·": "€ / an ·",
    "% of price": "% du prix",
    "% of rent": "% du loyer",
    # Link grids (partials/*-links.html, *_links())
    "Net salary for other common wages": "Salaire net selon le brut annuel",
    "Net salary by monthly wage": "Salaire net selon le brut mensuel",
    "{amount} gross to net in Spain": "{amount} brut en net en Espagne",
    "{amount} gross per month to net in Spain": "{amount} brut par mois en net",
    "Autónomo net pay by annual net revenue": "Net d’un autónomo selon son bénéfice",
    "What an autónomo must earn to take home...": "Quel bénéfice pour le net que vous visez",
    "Autónomo net pay on {amount} a year in Spain": "Autónomo avec {amount} de bénéfice par an",
    "What an autónomo must earn to take home {amount} a month": "Autónomo\u00a0: {amount} net par mois",
    "Rental yield by purchase price": "Rendement locatif selon le prix d’achat",
    "Rental yield on a {amount} property in Spain": "Rendement d’un logement à {amount}",
    # calculator-net-salary.html
    "Spain Net Salary Calculator": "Simulateur de salaire net en Espagne",
    "Your payslip after Social Security and IRPF, what the Renta will refund or charge, and how your take-home pay compares across every region, including the foral Navarre and Basque Country.": "Votre salaire après cotisations sociales et impôt sur le revenu (IRPF), ce que la déclaration de revenus (Renta) vous rendra ou vous fera payer, et votre net dans chaque région, y compris la Navarre et le Pays basque, qui ont leur propre régime fiscal.",
    "Calculator views": "Vues du simulateur",
    "Tax brackets by region": "Tranches par région",
    "Jump to your payslip ↓": "Voir votre fiche de paie ↓",
    "Salary": "Salaire",
    "I know my": "Je connais mon",
    "Gross salary": "Salaire brut",
    "Target net pay": "Net visé",
    "Gross: work out your net pay. Target net: work out the gross salary you need to take home that amount.": "Salaire brut\u00a0: le simulateur calcule votre net. Net visé\u00a0: il calcule le salaire brut qu’il vous faut pour toucher ce montant.",
    "Amount per": "Montant par",
    "Adjust the amount": "Régler le montant",
    "Payslips a year": "Versements par an",
    "14 prorated": "14 répartis",
    "14: two extra payslips, usually in June and December. Prorated: the two extras are spread over 12 equal payslips. Your yearly total is the same.": "14\u00a0: deux mois supplémentaires (pagas extra), en général en juin et en décembre. Répartis\u00a0: les deux pagas extra sont étalées sur 12 versements égaux. Le total de l’année est le même.",
    "Where you live": "Où vous habitez",
    "Your tax residence is the region where you spent the most days of the year; it sets the regional half of IRPF. Ceuta and Melilla residents pay 40% of the IRPF.": "Votre résidence fiscale est la région où vous avez passé le plus de jours dans l’année. Elle détermine la moitié régionale de l’IRPF. À Ceuta et à Melilla, les habitants ne paient que 40\u00a0% de l’IRPF.",
    "Payslip withholding uses one national table, so it is the same in every region; the regional difference shows up at the Renta. The Basque Country and Navarre are different: they run their own (foral) IRPF and withholding tables, and the Beckham law does not apply there.": "La retenue à la source (IRPF) suit un barème national\u00a0: elle est la même dans toutes les régions, et la différence apparaît avec la Renta. Le Pays basque et la Navarre font exception\u00a0: ils ont leur propre IRPF et leurs propres barèmes de retenue (régime foral), et la loi Beckham ne s’y applique pas.",
    "Tax regime": "Régime fiscal",
    "Standard": "Normal",
    "Beckham law": "Loi Beckham",
    "Beckham law: special regime for people who moved to Spain for work (art. 93 LIRPF). 24% flat up to €600,000, 47% above, no deductions. Region and family do not change the tax. Not available in Navarre or the Basque Country.": "Loi Beckham\u00a0: régime spécial pour les personnes venues travailler en Espagne (art.\u00a093 LIRPF). Taux fixe de 24\u00a0% jusqu’à 600\u00a0000\u00a0€, 47\u00a0% au-delà, sans déduction. La région et la famille ne changent rien à l’impôt. Ce régime n’existe pas en Navarre ni au Pays basque.",
    "About you": "Votre situation",
    "Age": "Âge",
    "Under 65": "Moins de 65",
    "From 65 your personal minimum rises by €1,150, and by €1,400 more from 75.": "À partir de 65\u00a0ans, votre abattement personnel augmente de 1\u00a0150\u00a0€, et de 1\u00a0400\u00a0€ de plus à partir de 75\u00a0ans.",
    "Contract": "Contrat",
    "Permanent": "Durée indéterminée",
    "Temporary (under 1 year)": "Temporaire (<\u00a01\u00a0an)",
    "Temporary contracts pay 1.60% unemployment contribution instead of 1.55%, and contracts under a year have a 2% minimum withholding.": "Avec un contrat temporaire, la cotisation chômage est de 1,60\u00a0% au lieu de 1,55\u00a0%. Si le contrat dure moins d’un an, la retenue est d’au moins 2\u00a0%.",
    "Your disability": "Votre handicap",
    "Officially recognised degree. It raises your minimum and your deductible expenses. \"With help\" means you need assistance from others or have reduced mobility.": "Taux reconnu officiellement. Il augmente votre abattement et vos frais déductibles. «\u00a0Avec aide\u00a0» veut dire que vous avez besoin de l’aide d’une autre personne ou que votre mobilité est réduite.",
    "None or under 33%": "Aucun ou moins de 33\u00a0%",
    "33% to 64%": "De 33 à 64\u00a0%",
    "33% to 64%, with help or reduced mobility": "De 33 à 64\u00a0%, avec aide ou mobilité réduite",
    "65% or more": "65\u00a0% ou plus",
    "Joint tax return": "Déclaration commune",
    "Joint return (tributación conjunta): €3,400 off the base for a married couple, assumed here with a spouse without income; €2,150 for a single parent living with their children. On the payslip this only changes the income below which nothing is withheld, so above about €17,000 the withholding stays the same and the saving comes at the Renta. Basque Country: 4,896 € off the base for any family unit. Navarre: your spouse’s own personal minimum (2,364 €) or +668 € for a single parent, taken off the tax.": "Déclaration commune (tributación conjunta)\u00a0: 3\u00a0400\u00a0€ de moins sur la base imposable pour un couple marié, ici avec un conjoint sans revenu, et 2\u00a0150\u00a0€ pour un parent seul qui vit avec ses enfants. Sur la fiche de paie, elle change seulement le revenu en dessous duquel rien n’est retenu\u00a0: au-delà d’environ 17\u00a0000\u00a0€, la retenue reste la même et le gain arrive avec la Renta. Pays basque\u00a0: 4\u00a0896\u00a0€ de moins sur la base pour toute famille. Navarre\u00a0: l’abattement personnel du conjoint (2\u00a0364\u00a0€) ou 668\u00a0€ de plus pour un parent seul, déduits de l’impôt.",
    "No, individual return": "Non, déclaration individuelle",
    "Married, spouse without income": "Couple marié, conjoint sans revenu",
    "Single parent with children": "Parent seul avec enfants",
    "Moved town for this job": "Déménagement pour ce poste",
    "Geographic mobility: if you accepted a job that made you move your home to another municipality, you deduct €2,000 more in the year of the move and the next one.": "Mobilité géographique\u00a0: si un nouveau poste vous a fait déménager dans une autre commune, vous déduisez 2\u00a0000\u00a0€ de plus l’année du déménagement et l’année suivante.",
    "Family": "Famille",
    "Children under 3": "Moins de 3\u00a0ans",
    "Children (and adopted or fostered children) under 3 who live with you. Each adds an extra €2,800 to the minimum.": "Enfants de moins de 3\u00a0ans qui vivent avec vous, y compris les enfants adoptés ou accueillis. Chacun ajoute 2\u00a0800\u00a0€ à l’abattement.",
    "Children 3–24": "Enfants 3–24\u00a0ans",
    "Children aged 3 to 24 who live with you and earn under €8,000 a year. Disabled children count at any age.": "Enfants de 3 à 24\u00a0ans qui vivent avec vous et gagnent moins de 8\u00a0000\u00a0€ par an. Les enfants en situation de handicap comptent à tout âge.",
    "Shared with the other parent": "Partagés avec l’autre parent",
    "Each parent applies half of the child minimum when both are entitled to it, e.g. with shared custody or separate tax returns.": "Chaque parent applique la moitié de l’abattement pour enfants quand les deux y ont droit, par exemple en cas de garde partagée ou de déclarations séparées.",
    "Children with a disability": "Enfants avec un handicap",
    "Add a child with an officially recognised disability. They must also be counted above.": "Ajoutez un enfant dont le handicap est reconnu officiellement. Il doit aussi être compté plus haut.",
    "Add child": "Ajouter un enfant",
    "Parents 65–74": "Parents 65–74\u00a0ans",
    "Parents or grandparents aged 65 to 74 who live with you at least half the year and earn under €8,000.": "Parents ou grands-parents de 65 à 74\u00a0ans qui vivent avec vous au moins la moitié de l’année et gagnent moins de 8\u00a0000\u00a0€.",
    "Parents 75+": "Parents 75\u00a0ans et +",
    "Parents or grandparents aged 75 or older who live with you. Each adds €1,400 on top.": "Parents ou grands-parents de 75\u00a0ans ou plus qui vivent avec vous. Chacun ajoute encore 1\u00a0400\u00a0€.",
    "Parents with a disability": "Parents avec un handicap",
    "Add a parent or grandparent with an officially recognised disability who lives with you. Count them above if 65 or older; a younger one is counted automatically.": "Ajoutez un parent ou un grand-parent qui vit avec vous et dont le handicap est reconnu officiellement. À partir de 65\u00a0ans, comptez-le aussi plus haut\u00a0; en dessous, il est compté automatiquement.",
    "Add parent": "Ajouter un parent",
    "Flexible pay": "Avantages salariaux",
    "Benefits paid instead of salary are free of IRPF up to a limit, but still pay Social Security.": "Les avantages versés à la place du salaire sont exonérés d’IRPF jusqu’à un plafond, mais ils restent soumis aux cotisations sociales.",
    "Health insurance": "Assurance santé",
    "Private health insurance through your employer. Tax-free up to €500 per insured person (€1,500 if disabled).": "Assurance santé privée par votre employeur. Exonérée jusqu’à 500\u00a0€ par personne assurée (1\u00a0500\u00a0€ en cas de handicap).",
    "People": "Personnes",
    "Insured people: you, your spouse and children. €500 each is tax-free.": "Personnes assurées\u00a0: vous, votre conjoint et vos enfants. 500\u00a0€ par personne sont exonérés.",
    "{label}: how it is paid": "{label}\u00a0: mode de paiement",
    "From my salary": "Sur mon salaire",
    "On top of salary": "En plus du salaire",
    "Meal card": "Carte repas",
    "Ticket or card for meals on working days. Tax-free up to €11 a day (about €2,420 a year).": "Ticket ou carte pour les repas des jours travaillés. Exonéré jusqu’à 11\u00a0€ par jour (environ 2\u00a0420\u00a0€ par an).",
    "Public transport": "Transports",
    "Transport card for commuting. Tax-free up to €1,500 a year.": "Carte de transport pour aller au travail. Exonérée jusqu’à 1\u00a0500\u00a0€ par an.",
    "Nursery": "Crèche",
    "Nursery school fees for children under 3, paid to the school. Fully tax-free.": "Frais de crèche pour les enfants de moins de 3\u00a0ans, payés directement à l’établissement. Entièrement exonérés.",
    "Pension and more": "Retraite et autres",
    "Your pension plan": "Votre plan de retraite",
    "What you pay into a pension plan. It reduces your taxable base by up to €1,500, or more through a company plan.": "Ce que vous versez sur un plan de retraite. Votre base imposable baisse de 1\u00a0500\u00a0€ au maximum, ou plus avec un plan d’entreprise.",
    "Employer pension": "Plan d’entreprise",
    "What your employer pays into your company pension plan. It is taxable pay, but you deduct it again, up to €8,500.": "Ce que votre employeur verse sur votre plan de retraite d’entreprise. Cette somme est imposable, mais vous la déduisez ensuite, jusqu’à 8\u00a0500\u00a0€.",
    "Hours a week": "Heures par semaine",
    "Used for your net hourly pay (hours × 52 weeks).": "Pour calculer votre net par heure (heures × 52 semaines).",
    "Accident insurance": "Accidents du travail",
    "Workplace accident premium (AT/EP) your employer pays. It depends on the activity: about 1.5% for offices, up to 7% for construction.": "Cotisation accidents du travail (AT/EP) payée par votre employeur. Elle dépend de l’activité\u00a0: environ 1,5\u00a0% dans un bureau, jusqu’à 7\u00a0% dans le bâtiment.",
    "Your monthly payslip": "Votre fiche de paie du mois",
    "Monthly payslip breakdown": "Détail de la fiche de paie",
    "You keep": "Il vous reste",
    "At the Renta": "Avec la Renta",
    "Payslip withholding vs the tax you really owe": "Retenue sur salaire et impôt réellement dû",
    "Where your employer's money goes": "Où va l’argent de votre employeur",
    "How it's calculated": "Le détail du calcul",
    "Social Security": "Cotisations sociales",
    "Annual IRPF (your Renta)": "IRPF de l’année (votre Renta)",
    "Tax brackets": "Tranches d’imposition",
    "Combine state and regional": "État et région réunis",
    "Tax brackets, scrolls horizontally": "Tranches d’imposition, défilement horizontal",
    "Payslip withholding": "Retenue IRPF sur salaire",
    "Employer cost": "Coût pour l’employeur",
    "The same salary in every region": "Le même salaire dans chaque région",
    "Net pay by region, scrolls horizontally": "Net par région, défilement horizontal",
    "Difference": "Écart",
    "IRPF brackets, scrolls horizontally": "Tranches de l’IRPF, défilement horizontal",
    "Taxable base": "Base imposable",
    "State": "État",
    "h": "h",
    "Regional": "Région",
    "Every region at a glance": "Toutes les régions d’un coup d’œil",
    "Combined state and regional rate on the first euro, at 30,000 €, at 60,000 € and at the top. Click a region to see its full scale.": "Taux de l’État et de la région cumulés\u00a0: sur le premier euro, à 30\u00a0000\u00a0€, à 60\u00a0000\u00a0€ et au maximum. Cliquez sur une région pour voir tout son barème.",
    "Rates by region, scrolls horizontally": "Taux par région, défilement horizontal",
    "First €": "1er\u00a0€",
    "30,000 €": "30\u00a0000\u00a0€",
    "60,000 €": "60\u00a0000\u00a0€",
    "Top": "Maximum",
    "Top from": "Maximum dès",
    "Share your calculation: the link keeps every setting.": "Partagez votre calcul\u00a0: le lien garde toutes vos données.",
    # calculator-net-salary-amount.html
    "Net a month, 12 payments": "Net par mois, 12 versements",
    "{amount} on the payslip": "{amount} sur la fiche de paie",
    "Net a month, 14 payments": "Net par mois, 14 versements",
    "plus 2 extra payslips of {amount}": "plus 2 pagas extra de {amount}",
    "from {amount} gross": "sur {amount} brut",
    "From {amount} gross to net": "De {amount} brut au net",
    "Employee Social Security (6.5%)": "Cotisations sociales du salarié (6,5\u00a0%)",
    "IRPF income tax": "Impôt sur le revenu (IRPF)",
    "Net pay after the Renta": "Net après la Renta",
    "Effective rate (Social Security + IRPF)": "Taux effectif (cotisations + IRPF)",
    "Tax on your next euro (IRPF)": "Taux marginal (IRPF sur le prochain euro)",
    "IRPF withheld on your payslips": "IRPF retenu sur vos fiches de paie",
    "Expected Renta refund": "Remboursement prévu avec la Renta",
    "Expected Renta payment": "Solde à payer avec la Renta",
    "What the employer pays in total": "Coût total pour l’employeur",
    "{amount} gross in every region": "{amount} brut dans chaque région",
    "Net pay after the Renta, best first. Madrid is highlighted.": "Net après la Renta, du plus élevé au plus bas. Madrid est en surbrillance.",
    "Neighbouring wages": "Salaires proches",
    "Estimate based on the {year} Social Security rates and AEAT IRPF scales; regional deductions are not included. Not tax advice.": "Estimation d’après les taux de cotisation {year} et les barèmes IRPF du fisc (Agencia Tributaria), sans les déductions régionales. Ceci n’est pas un conseil fiscal.",
    # calculator-autonomo.html
    "Autónomo Tax Calculator Spain": "Simulateur d’impôts pour autónomos en Espagne",
    "Taxes for autónomos in Spain, whether you freelance or are self-employed: Social Security quota + IRPF by region, income and family situation.": "Ce que paie un travailleur indépendant (autónomo) en Espagne\u00a0: cotisation à la Sécurité sociale (cuota) et impôt sur le revenu (IRPF), selon la région, le bénéfice et la famille.",
    "Annual net revenues": "Bénéfice annuel",
    "Your total annual net revenue before any deductions. This is the starting point for all calculations — SS bracket, expenses deduction, and IRPF base are all derived from this figure.": "Votre bénéfice de l’année, c’est-à-dire recettes moins dépenses professionnelles, avant toute autre déduction. Tout le calcul part de ce chiffre\u00a0: tranche de cotisation, déduction forfaitaire et base de l’IRPF.",
    "Tax region": "Région",
    "Your autonomous community determines the regional half of your IRPF. Each region sets its own tax brackets and rates independently. Madrid is the lowest (top rate ~20.5%), Valencia among the highest (top rate ~29.5%).": "Votre communauté autonome détermine la moitié régionale de votre IRPF. Chaque région fixe ses propres tranches et ses propres taux. Madrid a les plus bas (taux maximum d’environ 20,5\u00a0%), la Communauté valencienne est parmi les plus chères (environ 29,5\u00a0%).",
    "Navarre and the Basque Country use a separate foral tax system and aren't supported yet.": "La Navarre et le Pays basque ont leur propre système fiscal (régime foral) et ne sont pas encore disponibles ici.",
    "Autónomo type": "Type d’autónomo",
    "Affects the SS bracket deduction: Individual = 7% of revenue (no cap). Director of your own SL = 3% (no cap). IRPF always uses a flat 10% deduction for everyone, on net profit after Social Security (max €3,000 in 2026).": "Ce choix change la déduction qui sert à fixer votre tranche de cotisation\u00a0: 7\u00a0% du bénéfice pour un autónomo classique, 3\u00a0% avec votre propre société (SL), sans plafond. Pour l’IRPF, la déduction forfaitaire est la même pour tous\u00a0: 10\u00a0% du bénéfice après cotisations (3\u00a0000\u00a0€ au maximum en 2026).",
    "Individual freelancer": "Autónomo classique",
    "Company director / shareholder": "Autónomo avec société",
    "Time as autónomo": "Ancienneté comme autónomo",
    "New autonomos (first 12 months) pay a flat Tarifa Plana of €80/month plus the MEI levy, about €88.65/month in 2026. After month 12, the standard bracket-based quota applies.": "Les nouveaux autónomos paient pendant 12 mois un tarif réduit (tarifa plana) de 80\u00a0€ par mois plus le supplément MEI, soit environ 88,65\u00a0€ par mois en 2026. Ensuite, la cotisation normale de votre tranche s’applique.",
    "< 1 year (tarifa plana ≈ €89/mo)": "< 1\u00a0an (tarifa plana ≈ 89\u00a0€/mois)",
    "1–2 years": "1–2\u00a0ans",
    "> 2 years": "> 2\u00a0ans",
    "Personal circumstances (optional)": "Situation personnelle (facultatif)",
    "Age affects your personal minimum allowance, which reduces IRPF. Under 65: base €5,550. Age 65–74: +€1,150. Age 75+: +€1,400 additional. These are the state amounts; Madrid, Valencia, Andalucía and some other regions use higher ones for the regional half.": "L’âge change votre abattement personnel (mínimo personal), qui réduit l’IRPF. Moins de 65\u00a0ans\u00a0: 5\u00a0550\u00a0€. De 65 à 74\u00a0ans\u00a0: +1\u00a0150\u00a0€. À partir de 75\u00a0ans\u00a0: encore +1\u00a0400\u00a0€. Ce sont les montants de l’État\u00a0; Madrid, la Communauté valencienne, l’Andalousie et quelques autres régions en appliquent de plus élevés pour leur moitié.",
    "Dependent children": "Enfants à charge",
    "Dependent children (under 25, living with you, income under €8,000/yr) increase your personal minimum: 1st child +€2,400 · 2nd +€2,700 · 3rd +€4,000 · 4th+ +€4,500 each (state amounts; several regions use higher ones for the regional half).": "Les enfants à charge (moins de 25\u00a0ans, vivant avec vous, revenu inférieur à 8\u00a0000\u00a0€ par an) augmentent votre abattement\u00a0: 1er enfant +2\u00a0400\u00a0€ · 2e +2\u00a0700\u00a0€ · 3e +4\u00a0000\u00a0€ · à partir du 4e, +4\u00a0500\u00a0€ chacun (montants de l’État\u00a0; plusieurs régions en appliquent de plus élevés pour leur moitié).",
    "Of which under 3 years old": "Dont moins de 3\u00a0ans",
    "Each child under 3 adds an extra €2,800 (state amount; higher in some regions) to your personal minimum on top of the base child allowance. Must not exceed the total number of dependent children.": "Chaque enfant de moins de 3\u00a0ans ajoute encore 2\u00a0800\u00a0€ à votre abattement (montant de l’État, plus élevé dans certaines régions). Ce nombre ne peut pas dépasser celui des enfants à charge.",
    "Disability level": "Taux de handicap",
    "Disability allowances added to your personal minimum: 33–64% disability +€3,000 (plus €3,000 more with reduced mobility, total €6,000) · 65%+ disability +€12,000 always (€9,000 + €3,000 mobility supplement).": "Ce qui s’ajoute à votre abattement\u00a0: handicap de 33 à 64\u00a0%, +3\u00a0000\u00a0€ (et 3\u00a0000\u00a0€ de plus en cas de mobilité réduite, soit 6\u00a0000\u00a0€) · 65\u00a0% ou plus, toujours +12\u00a0000\u00a0€ (9\u00a0000\u00a0€ + 3\u00a0000\u00a0€ pour la mobilité).",
    "None": "Aucun",
    "33%+ (moderate)": "33\u00a0% ou plus",
    "65%+ (severe)": "65\u00a0% ou plus",
    "Reduced mobility": "Mobilité réduite",
    "Reduced mobility (movilidad reducida) or need for third-party assistance: adds €3,000 on top of a 33–64% disability allowance (total €6,000). At 65%+ disability the €3,000 supplement applies automatically.": "Mobilité réduite (movilidad reducida) ou besoin de l’aide d’une autre personne\u00a0: 3\u00a0000\u00a0€ de plus pour un handicap de 33 à 64\u00a0% (6\u00a0000\u00a0€ au total). À partir de 65\u00a0%, ces 3\u00a0000\u00a0€ sont ajoutés automatiquement.",
    "Dependent parents 65+": "Parents de 65\u00a0ans et +",
    "Each cohabiting parent over 65 (or disabled, any age) adds €1,150. They must live with you and have annual income under €8,000 (excl. exempt income).": "Chaque parent de plus de 65\u00a0ans (ou en situation de handicap, à tout âge) ajoute 1\u00a0150\u00a0€. Il doit vivre avec vous et avoir un revenu inférieur à 8\u00a0000\u00a0€ par an (hors revenus exonérés).",
    "Of which over 75": "Dont plus de 75\u00a0ans",
    "Each cohabiting parent over 75 adds an extra €1,400 on top of the €1,150 above. Cannot exceed the number of dependent parents 65+. Same cohabitation and income conditions apply.": "Chaque parent de plus de 75\u00a0ans qui vit avec vous ajoute 1\u00a0400\u00a0€ aux 1\u00a0150\u00a0€ ci-dessus. Ce nombre ne peut pas dépasser celui des parents de plus de 65\u00a0ans. Les conditions de logement et de revenu sont les mêmes.",
    "Tarifa plana — flat €80/month for first 12 months, plus the MEI levy (≈ €88.65/month charged). €80 was set for 2023–2025; no 2026 rule has fixed a new amount yet, so this is an estimate.": "Tarifa plana\u00a0: 80\u00a0€ par mois pendant les 12 premiers mois, plus le supplément MEI (≈ 88,65\u00a0€ prélevés par mois). Les 80\u00a0€ ont été fixés pour les années 2023 à 2025. Aucune règle n’a encore fixé de montant pour 2026, c’est donc une estimation.",
    "60% Ceuta/Melilla reduction applied (art. 68.4 LIRPF). It covers income earned in Ceuta or Melilla, so this assumes your activity is carried on there.": "La réduction de 60\u00a0% pour Ceuta et Melilla est appliquée (art.\u00a068.4 LIRPF). Elle concerne les revenus gagnés sur place\u00a0: le calcul suppose donc que vous y exercez votre activité.",
    "Net take-home": "Ce qu’il vous reste",
    "Monthly SS": "Cotisation / mois",
    "SS bracket": "tranche",
    "Total IRPF": "IRPF total",
    "effective rate": "taux effectif",
    "Total tax burden": "Total des prélèvements",
    "SS": "Cotis.",
    "Net": "Net",
    "Gross revenues": "Bénéfice",
    "Social Security (annual)": "Cotisation (par an)",
    "General expenses deduction (IRPF · 10% after SS)": "Déduction forfaitaire (IRPF · 10\u00a0% après cotisation)",
    "SS bracket basis (expenses deduction)": "Déduction pour fixer la tranche de cotisation",
    "Reduced net income": "Base de l’IRPF",
    "IRPF — state component": "IRPF, part de l’État",
    "IRPF — regional component": "IRPF, part régionale",
    "How IRPF is calculated": "Comment l’IRPF est calculé",
    "Effective SS rate:": "Taux effectif de cotisation\u00a0:",
    "Effective IRPF rate:": "Taux effectif de l’IRPF\u00a0:",
    "Total tax burden:": "Total des prélèvements\u00a0:",
    "Results are approximate and for educational purposes only. Tax rules change frequently. Consult a gestor or tax advisor for professional advice.": "Ces résultats sont approximatifs et donnés à titre indicatif. Les règles fiscales changent souvent. Pour un avis professionnel, adressez-vous à une gestoría ou à un conseiller fiscal.",
    "Know a fellow autónomo? Share this calculator.": "Vous connaissez d’autres autónomos\u00a0? Partagez ce simulateur.",
    # calculator-autonomo-amount.html
    "Assumes {year} rules, an established autónomo (2+ years), individual, living in Madrid, age 35, no dependants. Net revenue means income after business expenses, before Social Security and IRPF.": "Calcul selon les règles de {year} pour un autónomo classique, à son compte depuis au moins 2\u00a0ans, 35\u00a0ans, domicilié à Madrid, sans personne à charge. Le bénéfice, ce sont les recettes moins les dépenses professionnelles, avant cotisation et IRPF.",
    "Net revenue needed a year": "Bénéfice annuel nécessaire",
    "First year, tarifa plana": "1re année, tarifa plana",
    "You take home": "Il vous reste",
    "a month after quota and IRPF": "par mois après cotisation et IRPF",
    "Net a month, established": "Net par mois, cotisation normale",
    "{amount} quota a month": "{amount} de cotisation par mois",
    "Net a month, tarifa plana": "Net par mois, tarifa plana",
    "first 12 months, €80 + MEI quota": "12 premiers mois, 80\u00a0€ + MEI",
    "from {amount} net revenue": "sur {amount} de bénéfice",
    "From {amount} net revenue to take-home pay": "De {amount} de bénéfice au net",
    "Net revenue": "Bénéfice",
    "Social Security quota ({amount} a month, bracket {bracket})": "Cotisation d’autónomo ({amount} par mois, tranche {bracket})",
    "IRPF income tax ({rate} of revenue)": "Impôt sur le revenu IRPF ({rate} du bénéfice)",
    "Take-home pay": "Net",
    "Total burden (Social Security + IRPF)": "Total des prélèvements (cotisation + IRPF)",
    "IRPF taxable base (after quota and {amount} allowance)": "Base de l’IRPF (après cotisation et {amount} de déduction forfaitaire)",
    "Personal minimum": "Abattement personnel",
    "{amount} net revenue in every region": "{amount} de bénéfice dans chaque région",
    "Take-home pay after Social Security and IRPF, best first. Madrid is highlighted.": "Net après cotisation et IRPF, du plus élevé au plus bas. Madrid est en surbrillance.",
    "Take-home pay by region, scrolls horizontally": "Net par région, défilement horizontal",
    "Neighbouring amounts": "Montants proches",
    # calculator-property-buying-cost.html
    "Spain Property Buying Cost Calculator": "Simulateur de frais d’achat immobilier en Espagne",
    "ITP, IVA/IGIC & AJD stamp duty plus notary and registry fees — by region.": "Calculez les frais d’achat dans chaque région\u00a0: droits de mutation (ITP) pour l’ancien, IVA ou IGIC et droit de timbre (AJD) pour le neuf, plus le notaire et le registre foncier.",
    "Property price": "Prix d’achat",
    "The agreed purchase price of the property. All taxes (ITP, IVA/IGIC, AJD) are calculated as a percentage of this figure. Minimum €10,000.": "Le prix convenu pour le logement. Toutes les taxes (ITP, IVA/IGIC, AJD) sont un pourcentage de ce montant. Minimum 10\u00a0000\u00a0€.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%). Madrid and Navarre are among the cheapest at 6% ITP; Catalunya tops out at 13% on high-value resales.": "Votre communauté autonome fixe le taux des droits de mutation (ITP, de 3 à 13\u00a0%) et du droit de timbre (AJD, de 0 à 1,5\u00a0%). Madrid et la Navarre sont parmi les moins chères, avec 6\u00a0% d’ITP. La Catalogne monte jusqu’à 13\u00a0% pour les logements anciens les plus chers.",
    "ITP rates shown are general rates — reduced rates may apply for first homes, under-35s, families and rural areas.": "Ce sont les taux généraux de l’ITP. Des taux réduits existent parfois pour un premier logement, les moins de 35\u00a0ans, les familles et les zones rurales.",
    "Resale (second-hand) homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.": "Pour un logement ancien, vous payez les droits de mutation (ITP). Pour un logement neuf, 10\u00a0% d’IVA plus le droit de timbre (AJD). Jamais les deux. À la place de l’IVA, les Canaries appliquent 7\u00a0% d’IGIC, et Ceuta (0,5\u00a0%) et Melilla (4\u00a0%) appliquent l’IPSI.",
    "Resale (second-hand)": "Logement ancien",
    "New build": "Neuf",
    "Calculate buying costs": "Calculer les frais d’achat",
    "Total buying costs": "Total des frais d’achat",
    "Total taxes": "Total des taxes",
    "Notary & Registry": "Notaire et registre",
    "Cost breakdown": "Détail des frais",
    "You may qualify for a reduced rate": "Vous avez peut-être droit à un taux réduit",
    "Reduced ITP or AJD rates may apply if: you are under 35, this is your first home, you have a large family (3+ children) or a disability ≥33%. Check with your regional tax authority (comunidad autónoma).": "L’ITP ou l’AJD peuvent être réduits si vous avez moins de 35\u00a0ans, si c’est votre premier logement, si vous avez une famille nombreuse (3 enfants ou plus) ou un handicap d’au moins 33\u00a0%. Renseignez-vous auprès de l’administration fiscale de votre région (comunidad autónoma).",
    "Buying in Spain? Share this calculator.": "Quelqu’un autour de vous achète en Espagne\u00a0? Partagez ce simulateur.",
    # calculator-rental-yield.html
    "Spain Rental Yield Calculator": "Simulateur de rendement locatif en Espagne",
    "Net rental yield after tax, gross yield, cash-on-cash, IRR and monthly cash flow — for residents and non-residents, with Spanish purchase, rental and sale taxes.": "Ce que rapporte un logement loué en Espagne\u00a0: rendement brut et net, rendement des fonds propres (cash-on-cash), taux de rendement interne (TRI) et cash-flow par mois. Les taxes et impôts espagnols à l’achat, pendant la location et à la revente sont comptés, pour les résidents et les non-résidents.",
    "Jump to results ↓": "Voir les résultats ↓",
    "Purchase": "Achat",
    "Purchase price": "Prix d’achat",
    "The agreed price of the property. Purchase taxes are calculated on it. Minimum €10,000.": "Le prix convenu pour le logement. Les taxes à l’achat se calculent sur ce montant. Minimum 10\u00a0000\u00a0€.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%) used for the purchase.": "Votre communauté autonome fixe le taux des droits de mutation (ITP, de 3 à 13\u00a0%) et du droit de timbre (AJD, de 0 à 1,5\u00a0%) payés à l’achat.",
    "Resale homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.": "Pour un logement ancien, vous payez les droits de mutation (ITP). Pour un logement neuf, 10\u00a0% d’IVA plus le droit de timbre (AJD). Jamais les deux. À la place de l’IVA, les Canaries appliquent 7\u00a0% d’IGIC, et Ceuta (0,5\u00a0%) et Melilla (4\u00a0%) appliquent l’IPSI.",
    "Resale": "Ancien",
    "Closing costs": "Frais d’achat",
    "Notary, land registry, gestoría and valuation, as a percentage of the price. Purchase tax is added separately. 1.5–2.5% is typical.": "Notaire, registre foncier, gestoría et expertise, en pourcentage du prix. La taxe à l’achat est comptée à part. En général, de 1,5 à 2,5\u00a0%.",
    "Include renovation": "Avec des travaux",
    "Add an initial renovation. It is added to your cash outlay and amortized separately, and the flat is not rented during the works.": "Ajoutez des travaux au départ. Leur coût augmente l’apport nécessaire et s’amortit séparément. Le logement n’est pas loué pendant le chantier.",
    "Renovation cost": "Coût des travaux",
    "Works duration": "Durée des travaux",
    "Months of the first year without rent.": "Mois sans loyer la première année.",
    "Value after repairs": "Valeur après travaux",
    "Estimated market value once the works are done. The sale price grows from this value.": "Valeur estimée du logement une fois les travaux finis. Le prix de revente évolue à partir de cette valeur.",
    "Rent & costs": "Loyer et charges",
    "Monthly rent": "Loyer mensuel",
    "Rent you charge per month in year 1, before vacancy.": "Le loyer que vous demandez par mois la 1re année, avant vacance locative.",
    "Vacancy": "Vacance",
    "Share of the year the flat stands empty or unpaid.": "Part de l’année où le logement est vide ou le loyer impayé.",
    "Rent growth": "Hausse du loyer",
    "Yearly rent increase. Regulated residential leases are limited by the rent-update index.": "Augmentation du loyer par an. Pour les baux d’habitation réglementés, elle est limitée par l’indice de révision des loyers.",
    "IBI": "Taxe foncière (IBI)",
    "Annual municipal property tax (Impuesto sobre Bienes Inmuebles).": "Impôt annuel de la commune sur les biens immobiliers (Impuesto sobre Bienes Inmuebles).",
    "Community fee": "Copropriété",
    "Monthly homeowners association fee.": "Charges de copropriété (comunidad) par mois.",
    "Home insurance": "Assurance logement",
    "Rent insurance": "Assurance loyers",
    "Optional non-payment insurance.": "Assurance facultative contre les loyers impayés.",
    "Maintenance": "Entretien",
    "Repairs and upkeep as a percentage of rent.": "Réparations et entretien, en pourcentage du loyer.",
    "Management": "Gestion",
    "Property manager fee as a percentage of rent. 0 if you self-manage.": "Frais d’agence de gestion, en pourcentage du loyer. 0 si vous gérez vous-même.",
    "Expense growth": "Hausse des charges",
    "Yearly increase of IBI, community fee and insurance. Maintenance and management follow the rent.": "Augmentation par an de l’IBI, des charges de copropriété et des assurances. L’entretien et la gestion suivent le loyer.",
    "Rent and expense growth start in year 2, so the year-1 yields and monthly cash flow stay the same. They move the IRR, profit when sold, the chart and the year-by-year table.": "Les hausses du loyer et des charges commencent la 2e année. Les rendements et le cash-flow de la 1re année ne bougent donc pas. Elles changent le TRI, le bénéfice à la revente, le graphique et le tableau par année.",
    "Financing": "Financement",
    "Use a mortgage": "Avec un prêt immobilier",
    "Down payment": "Apport sur le prix",
    "Share of the price paid in cash. Taxes and costs are paid in cash on top.": "Part du prix que vous payez sans prêt. Les taxes et les frais s’y ajoutent, eux aussi payés de votre poche.",
    "Interest rate": "Taux d’intérêt",
    "Fixed annual rate.": "Taux annuel fixe.",
    "Term": "Durée du prêt",
    "Opening fee": "Frais de dossier",
    "One-off bank fee, paid in cash.": "Frais de la banque, payés une seule fois et de votre poche.",
    "Tax residency": "Résidence fiscale",
    "Residents pay IRPF at their marginal rate. Non-residents pay IRNR: 19% (EU/EEA, on net income) or 24% (outside the EU/EEA, on gross rent).": "Les résidents paient l’IRPF à leur taux marginal. Les non-résidents paient l’IRNR\u00a0: 19\u00a0% (UE/EEE, sur le revenu net) ou 24\u00a0% (hors UE/EEE, sur le loyer brut).",
    "Spanish resident": "Résident en Espagne",
    "Non-resident (EU/EEA)": "Non-résident (UE/EEE)",
    "Non-resident (outside EU/EEA)": "Non-résident (hors UE/EEE)",
    "Marginal IRPF rate": "Taux marginal IRPF",
    "The rate on your next euro of income (state + regional), typically 19–47%. Rental income is added on top of your other income.": "Le taux appliqué à votre prochain euro de revenu (État + région), en général de 19 à 47\u00a0%. Les loyers s’ajoutent à vos autres revenus.",
    "Rental reduction": "Abattement location",
    "50%: standard long-term home let. 60%: renovated in the last 2 years, or lease signed before 26 May 2023. 70% / 90%: stressed housing zones, if conditions are met. A new 15–100% scale (RDL 29/2026) applies to leases signed from 1 December 2026. It is not modelled here, see the FAQ.": "50\u00a0%\u00a0: location classique de longue durée. 60\u00a0%\u00a0: logement rénové depuis moins de 2\u00a0ans, ou bail signé avant le 26 mai 2023. 70\u00a0% / 90\u00a0%\u00a0: zones tendues (zona tensionada), si les conditions sont remplies. Pour les baux signés à partir du 1er décembre 2026, un nouveau barème de 15 à 100\u00a0% s’applique (RDL 29/2026). Il n’est pas encore pris en compte ici, voir les questions fréquentes.",
    "Apply the Audiencia Nacional 2025 ruling (net base, under appeal)": "Appliquer l’arrêt de 2025 de l’Audience nationale (sur le revenu net, recours en cours)",
    "Judgment of 28 July 2025 (rec. 636/2021) lets non-EU owners deduct expenses. The Supreme Court has admitted an appeal, so the current rule is 24% on gross rent. Tick to see the best case: 24% on net income.": "L’arrêt du 28 juillet 2025 (rec. 636/2021) permet aux propriétaires hors UE de déduire leurs dépenses. Le Tribunal suprême a admis un recours\u00a0: la règle actuelle reste donc 24\u00a0% sur le loyer brut. Cochez pour voir le meilleur des cas\u00a0: 24\u00a0% sur le revenu net.",
    "Building share of value": "Part du bâti",
    "Amortization applies to the building only, not the land. Use the construction value ÷ total cadastral value from your IBI bill (valor catastral). 70% is a common default.": "L’amortissement porte sur le bâti, pas sur le terrain. Prenez sur votre avis d’IBI la valeur de la construction ÷ la valeur cadastrale totale (valor catastral). 70\u00a0% est une valeur courante.",
    "Exit": "Revente",
    "Holding period": "Durée de détention",
    "Years until you sell (1–50).": "Nombre d’années avant la revente (1–50).",
    "Property value growth": "Hausse de la valeur",
    "Average yearly increase of the property value.": "Augmentation moyenne de la valeur du logement par an.",
    "Selling costs": "Frais de vente",
    "Agent fee and other costs of selling, as a percentage of the sale price.": "Commission d’agence et autres frais, en pourcentage du prix de vente.",
    "Municipal plusvalía": "Plusvalía municipale",
    "Local land-value gain tax (plusvalía municipal), paid by the seller. Depends on your town and cadastral data; enter your own estimate.": "Impôt de la commune sur la hausse de valeur du terrain (plusvalía municipal), payé par le vendeur. Il dépend de votre commune et des données du cadastre. Indiquez votre propre estimation.",
    "Net yield": "Rendement net",
    "after expenses & tax, year 1": "après charges et impôt, 1re année",
    "Gross yield": "Rendement brut",
    "rent ÷ price": "loyers ÷ prix",
    "Cash-on-cash": "Cash-on-cash",
    "year 1, on cash invested": "1re année, sur l’apport",
    "Cash flow / month": "Cash-flow par mois",
    "year 1, after tax": "1re année, après impôt",
    "incl. sale": "vente comprise",
    "Cash needed up front": "Apport nécessaire",
    "Profit when sold": "Bénéfice à la revente",
    "Your position year by year": "Votre situation année par année",
    "Total net position (cash + property)": "Bilan total (argent + logement)",
    "Cumulative net cash flow + net equity (value − mortgage).": "Cash-flow net cumulé + part du logement qui vous appartient (valeur − capital restant dû).",
    "Total equity / asset value": "Part du logement qui vous appartient",
    "Property value with yearly appreciation, minus the mortgage still owed.": "Valeur du logement, hausse annuelle comprise, moins le capital restant dû.",
    "Cumulative net cash flow": "Cash-flow net cumulé",
    "Rent after costs, mortgage and tax, minus the cash you put in up front.": "Loyers après charges, prêt et impôt, moins l’apport versé au départ.",
    "Invested capital": "Capital investi",
    "Initial cash outlay + mortgage principal repaid to date.": "Apport de départ + capital du prêt déjà remboursé.",
    "Years since purchase. Tap or hover the chart to read a year.": "Années depuis l’achat. Touchez ou survolez le graphique pour lire une année.",
    "Year-1 rental tax": "Impôt sur les loyers, 1re année",
    "Over {n} years": {"one": "Bilan sur {n}\u00a0an", "other": "Bilan sur {n}\u00a0ans"},
    "Year-by-year table": "Tableau par année",
    "Year-by-year cash flow table, scrolls horizontally": "Cash-flow année par année, défilement horizontal",
    "Year": "Année",
    "Rent": "Loyers",
    "Expenses": "Charges",
    "Mortgage": "Prêt",
    "Interest": "Intérêts",
    "Tax": "Impôt",
    "Cash flow": "Cash-flow",
    "Cumulative": "Cumul",
    "IRR": "TRI",
    "NOI": "Net de charges",
    "Net operating income": "Loyers après charges (net operating income)",
    "Renting out a flat in Spain? Share this calculator.": "Quelqu’un autour de vous loue un logement en Espagne\u00a0? Partagez ce simulateur.",
    # calculator-rental-yield-amount.html
    "Net yield, resident": "Rendement net, résident",
    "after costs and tax, year 1": "après charges et impôt, 1re année",
    "{rent} a month, {annual} a year": "{rent} par mois, {annual} par an",
    "Cash flow a month": "Cash-flow par mois",
    "after costs and tax, no mortgage": "après charges et impôt, sans prêt",
    "Rent needed on a {amount} property": "Loyer nécessaire pour un logement à {amount}",
    "Monthly rent for each target gross yield and the net yield it leaves, by tax status. The {pct} row is the Spanish average.": "Le loyer mensuel pour chaque rendement brut visé, et le rendement net qui en reste selon le statut fiscal. La ligne {pct} correspond à la moyenne espagnole.",
    "Rent needed by target yield, scrolls horizontally": "Loyer nécessaire selon le rendement, défilement horizontal",
    "Rent a month": "Loyer par mois",
    "Rent a year": "Loyers par an",
    "Net, resident": "Net, résident",
    "Net, EU/EEA": "Net, UE/EEE",
    "Net, non-EU": "Net, hors UE",
    "From {rent} a month to net yield": "De {rent} par mois au rendement net",
    "Rent after 5% vacancy, minus running costs": "Loyers après 5\u00a0% de vacance et charges courantes",
    "Rental tax, Spanish resident": "Impôt sur les loyers, résident",
    "Rental tax, EU/EEA non-resident (19%)": "Impôt sur les loyers, non-résident UE/EEE (19\u00a0%)",
    "Rental tax, non-EU non-resident (24% on gross rent)": "Impôt sur les loyers, non-résident hors UE (24\u00a0% du loyer brut)",
    "Net yield: resident / EU/EEA / non-EU": "Rendement net\u00a0: résident / UE/EEE / hors UE",
    "Purchase tax (ITP, Madrid)": "Taxe à l’achat (ITP, Madrid)",
    "Closing costs (2%)": "Frais d’achat (2\u00a0%)",
    "Total invested": "Total investi",
    "IRR over 30 years, incl. sale": "TRI sur 30\u00a0ans, vente comprise",
    "{amount} property in every region": "Un logement à {amount} dans chaque région",
    "Net yield for a resident at {rent} a month, best first. Madrid is highlighted. Only the purchase tax changes.": "Rendement net d’un résident avec un loyer de {rent} par mois, du plus élevé au plus bas. Madrid est en surbrillance. Seule la taxe à l’achat change.",
    "Net yield by region, scrolls horizontally": "Rendement net par région, défilement horizontal",
    "Purchase tax": "Taxe à l’achat",
    "Neighbouring prices": "Prix proches",
    "Estimate based on {year} rules: regional ITP tables, art. 23.2 LIRPF reduction, IRNR rates of 19% and 24%. Rent is rounded to €5. Not tax advice. Last tax data verification: October 2026.": "Estimation selon les règles de {year}\u00a0: barèmes régionaux de l’ITP, abattement pour location (art.\u00a023.2 LIRPF), taux de l’IRNR de 19\u00a0% et 24\u00a0%. Loyers arrondis à 5\u00a0€. Ceci n’est pas un conseil fiscal. Dernière vérification des données fiscales\u00a0: octobre 2026.",

    # --- Calculator links in digests ---
    # STORY_TOOLS anchors ("Calculator:" lines in digests)
    "Autónomo tax calculator: your quota and IRPF": "votre cotisation et votre IRPF d’autónomo",
    "work out what you'd pay as an autónomo": "ce que vous paieriez comme autónomo",
    "self-employed in Spain: estimate your net income": "ce qu’il reste à un indépendant en Espagne",
    "Electricity bill calculator: PVPC vs fixed tariffs": "facture d’électricité, PVPC ou prix fixe",
    "check what your electricity bill should be": "à combien devrait s’élever votre facture d’électricité",
    "compare your power bill with the PVPC": "comparer votre facture d’électricité avec le PVPC",
    "Rental yield calculator: net yield after tax": "le rendement locatif net après impôt",
    "does a rental flat in Spain pay off?": "un appartement à louer en Espagne est-il rentable\u00a0?",
    "work out net rental yield and cash flow": "calculer le rendement locatif net et le cash-flow",
    "Property buying cost calculator: ITP, IVA and fees by region": "les frais d’achat par région, avec ITP et IVA",
    "what buying a home in Spain really costs": "ce que coûte vraiment un achat immobilier en Espagne",
    "estimate taxes and fees on a home purchase": "estimer les taxes et les frais d’un achat immobilier",
    "Spain net salary calculator: take-home pay after IRPF": "le salaire net en Espagne après IRPF",
    "work out your net salary in Spain": "calculer votre salaire net en Espagne",
    "what a gross salary means after tax": "ce qu’il reste d’un salaire brut après impôt",
    # story_amount_pages anchors
    "take-home pay on {amount} gross a month": "ce qu’il reste de {amount} brut par mois",
    "net pay on a {amount} gross salary in Spain": "le net pour {amount} brut par an en Espagne",
    "what an autónomo must bill to take home {amount} a month": "le bénéfice qu’il faut à un autónomo pour {amount} net par mois",
    "autónomo net pay on {amount} a year": "ce qu’il reste à un autónomo avec {amount} de bénéfice par an",
    "rental yield on a {amount} property in Spain": "le rendement locatif d’un logement à {amount} en Espagne",
    # Amount pages: heading of the article links where the page has no video
    "How autónomo tax works": "Comment fonctionnent les impôts d’un autónomo",
}

# (meta title, meta description) per category.
CATEGORY_META = {
    "economy": ("Économie en Espagne\u00a0: inflation, emploi, PIB | Spanified", "L’économie espagnole expliquée simplement\u00a0: croissance, inflation, salaires, données de la Banque d’Espagne. Ce qui change vos prix et votre épargne."),
    "politics": ("Politique en Espagne\u00a0: lois et élections | Spanified", "La politique espagnole sans le bruit\u00a0: alliances, élections régionales, nouvelles lois, relations avec l’UE. Ce que Madrid décide et ce que ça change."),
    "work": ("Travailler en Espagne\u00a0: salaire minimum, droits | Spanified", "Le travail en Espagne\u00a0: embauches, salaire minimum (SMI), droits des salariés, grèves et réformes. Pour ceux qui y travaillent ou qui y pensent."),
    "property": ("Immobilier en Espagne\u00a0: prix, crédit et lois | Spanified", "L’actualité de l’immobilier en Espagne\u00a0: prix par région, plafonnement des loyers, lois sur le logement, crédit. Pour acheteurs et propriétaires."),
    "events": ("Fêtes, jours fériés et grèves en Espagne | Spanified", "Ce qui se passe en Espagne\u00a0: jours fériés, fêtes, grèves qui touchent les voyageurs, grands rendez-vous culturels. La vie du pays, en bref."),
    "health": ("Santé en Espagne\u00a0: SNS et listes d’attente | Spanified", "La santé en Espagne\u00a0: système public (SNS), listes d’attente, nouveaux traitements et alertes sanitaires. Des infos pratiques quand on vit sur place."),
    "taxes": ("Impôts en Espagne\u00a0: IRPF, Renta et échéances | Spanified", "Les impôts en Espagne expliqués simplement\u00a0: tranches de l’IRPF, dates de la Renta et du modelo 720, déductions, réformes. Combien payer et quand."),
    "visa": ("Visas et séjour en Espagne\u00a0: NIE, TIE, règles | Spanified", "Visas et titres de séjour en Espagne\u00a0: visa nomade digital, loi Beckham, NIE et carte TIE, nouvelles règles. La paperasse, expliquée clairement."),
    "housing": ("Louer en Espagne\u00a0: loyers, droits du locataire | Spanified", "Louer et se loger en Espagne\u00a0: prix des loyers, droits des locataires (LAU), expulsions, plans logement des régions. Ce qui protège les locataires."),
    "migration": ("Immigration en Espagne\u00a0: arrivées et politique | Spanified", "Immigration en Espagne\u00a0: chiffres des arrivées, régularisation, intégration, services consulaires et parcours de ceux qui arrivent ou qui partent."),
    "culture": ("Culture en Espagne\u00a0: cinéma, livres, musées | Spanified", "La culture en Espagne\u00a0: cinéma, musique, livres, musées, archéologie, gastronomie et fêtes. Ce dont parle le pays, en bref."),
    "science": ("Sciences et nature en Espagne | Spanified", "Sciences et nature en Espagne\u00a0: découvertes des chercheurs espagnols, espace, faune, espaces protégés, mer et climat. Expliqué simplement."),
    "regions": ("À travers l’Espagne\u00a0: la vie des régions | Spanified", "Des histoires de toute l’Espagne, de la Galice aux Canaries\u00a0: projets locaux, traditions et découvertes dont on parle trop peu."),
}

# H1 of the category pages where it says more than the short name used in menus,
# chips and breadcrumbs. Optional; without an entry the H1 is that name.
CATEGORY_H1 = {
    "economy": "Économie en Espagne",
    "politics": "Politique en Espagne",
    "work": "Travailler en Espagne",
    "property": "Immobilier en Espagne",
    "events": "Événements en Espagne",
    "health": "Santé en Espagne",
    "taxes": "Impôts en Espagne",
    "visa": "Visas et titres de séjour en Espagne",
    "housing": "Louer et se loger en Espagne",
    "migration": "Immigration en Espagne",
    "culture": "Culture en Espagne",
    "science": "Sciences et nature en Espagne",
    "regions": "À travers l’Espagne",
}

# Intro paragraph on the category page.
CATEGORY_DESCRIPTIONS = {
    "economy": "L’économie de l’Espagne sans jargon\u00a0: croissance, inflation, emploi, fonds européens et ce que dit vraiment la Banque d’Espagne. Nous suivons les chiffres qui pèsent sur les prix, les salaires et l’épargne.",
    "politics": "Alliances, élections régionales, nouvelles lois, relations avec l’UE\u00a0: la politique espagnole, sans le bruit. En quelques lignes, ce qui a été décidé à Madrid et ce que ça change quand on vit en Espagne.",
    "work": "Embauches, droits des salariés, salaire minimum (SMI), grèves et réformes\u00a0: l’actualité du travail en Espagne. Utile si vous travaillez ici ou si vous y pensez.",
    "property": "Le marché immobilier espagnol en français\u00a0: prix des logements par région, nouvelles lois, plafonnement des loyers, prêts immobiliers. Pour ceux qui achètent, vendent ou possèdent un logement en Espagne.",
    "events": "Jours fériés, fêtes, grèves qui compliquent les voyages, grands moments de culture et de sport\u00a0: la vie de tous les jours en Espagne, en bref.",
    "health": "Le système public de santé (SNS), les listes d’attente, les nouveaux traitements et les alertes sanitaires en Espagne. Des infos pratiques, même si vous venez d’arriver.",
    "taxes": "Tranches de l’IRPF, dates limites (Renta, modelo 720), déductions et réformes du fisc espagnol, sans prise de tête. Ce que vous devez, quand, et ce qui a changé cette année.",
    "visa": "Visa nomade digital, loi Beckham, démarches pour le NIE et la carte TIE, changements des règles d’immigration\u00a0: le côté paperasse de la vie en Espagne, en clair.",
    "housing": "Prix des loyers, droits des locataires (LAU), chiffres des expulsions et plans logement des régions. Où va le marché de la location en Espagne, et ce qui vous protège quand vous êtes locataire.",
    "migration": "La vie entre deux pays\u00a0: chiffres des arrivées, politiques d’intégration, services consulaires et histoires de personnes qui viennent en Espagne ou qui en partent. Le côté humain des statistiques.",
    "culture": "La culture en Espagne\u00a0: cinéma, musique, livres, musées, archéologie, gastronomie, fêtes et traditions. Ce dont parle le pays, en bref.",
    "science": "Sciences et nature en Espagne\u00a0: ce que découvrent les chercheurs du pays, mais aussi l’espace, la faune, les espaces protégés, la mer et le climat. Expliqué simplement.",
    "regions": "Des histoires de toute l’Espagne, de la Galice aux Canaries\u00a0: projets locaux, traditions, découvertes et lieux qui changent. Ce dont les grands titres parlent trop peu.",
}

# Lists of (question, answer): the FAQ of /fr/subscribe and of the home page.
SUBSCRIBE_FAQ_ITEMS = [
    ("Combien d’e-mails vais-je recevoir\u00a0?", "Un par jour, vers 8\u00a0h (heure de Madrid), week-end compris."),
    ("C’est vraiment gratuit\u00a0?", "Oui. Rien n’est réservé à des abonnés payants. Votre adresse e-mail sert seulement à vous envoyer «\u00a0L’Espagne au quotidien\u00a0». Nous ne la vendons jamais."),
    ("Que se passe-t-il après l’inscription\u00a0?", "Vous recevez tout de suite un e-mail de confirmation. Cliquez sur le lien qu’il contient et «\u00a0L’Espagne au quotidien\u00a0» arrivera chaque jour. Si vous ne voyez rien au bout de quelques minutes, regardez dans les dossiers Spam ou Promotions."),
    ("Les textes sont-ils écrits par une IA\u00a0?", "L’IA aide à résumer les infos espagnoles et les traduit en français. Un rédacteur vérifie le choix des sujets et les résumés avant chaque envoi. Chaque info donne le lien vers sa source\u00a0: vous pouvez tout vérifier vous-même."),
]

FAQ_ITEMS = [
    ("Où lire l’actualité de l’Espagne en français\u00a0?", "Sur «\u00a0L’Espagne au quotidien\u00a0»\u00a0: chaque matin, une édition gratuite avec les grands sujets du jour en Espagne, en ligne et par e-mail. Chaque info renvoie à la source espagnole, si vous voulez lire l’article en entier."),
    ("«\u00a0L’Espagne au quotidien\u00a0», c’est un journal ou une newsletter\u00a0?", "Une newsletter. Nous ne faisons pas d’enquêtes\u00a0: nous parcourons les médias espagnols, nous résumons leurs infos en français et nous donnons le lien vers chaque source. L’IA nous aide, et un rédacteur vérifie les résumés avant chaque envoi."),
    ("Quels journaux espagnols lisez-vous\u00a0?", "Des médias nationaux et régionaux\u00a0: El País, Cinco Días, El Mundo, La Vanguardia, elDiario.es, El Confidencial, 20 Minutos, Heraldo, Diario Sur et Expansión, plus l’agence Europa Press. L’international n’y figure que s’il touche directement l’Espagne. La source est indiquée pour chaque info."),
    ("«\u00a0L’Espagne au quotidien\u00a0» remplace-t-elle un journal francophone sur l’Espagne\u00a0?", "Non, elle le complète. Vous avez chaque jour un tour d’horizon de cinq minutes, avec les liens vers les articles d’origine. Vous savez vite ce qui change pour les loyers, les impôts, les visas et le travail, et vous pouvez approfondir à la source ou dans un média francophone."),
    ("Quelle newsletter en français suivre sur l’Espagne\u00a0?", "«\u00a0L’Espagne au quotidien\u00a0» est gratuite\u00a0: un e-mail par jour, vers 8\u00a0h (heure de Madrid), sept jours sur sept, et cinq minutes de lecture sur ce qui touche la vie en Espagne. Pour vous faire une idée, lisez la dernière édition en ligne avant de vous abonner."),
    ("Spanified, c’est quoi\u00a0?", "Spanified est le site qui publie «\u00a0L’Espagne au quotidien\u00a0», la newsletter gratuite qui résume en français les infos importantes d’Espagne\u00a0: loyers, impôts, visas, travail et vie de tous les jours."),
    ("Quand sort une nouvelle édition\u00a0?", "Chaque matin, sept jours sur sept. Cinq minutes avec votre café, et vous êtes au courant."),
    ("C’est vraiment gratuit\u00a0?", "Oui, et ça le restera. Pas d’articles payants, pas de période d’essai."),
    ("Dans quelle langue sont les textes\u00a0?", "En français, avec des phrases courtes et claires. Les articles d’origine sont en espagnol, et chaque info y renvoie."),
    ("Où trouver les éditions précédentes\u00a0?", "Toutes les éditions restent en ligne dans les archives, classées par date."),
]


# --- Amount pages -------------------------------------------------------------
# Sentences of the programmatic calculator pages. `c` is the page context of
# build.py (net_salary_page_context etc.); every amount in it is formatted.

# "in <region>" with its preposition and article, by region id: "à Madrid",
# "au Pays basque", "aux Baléares". For another case add a dict like this one.
REGIONS_IN = {
    "andalucia": "en Andalousie",
    "aragon": "en Aragon",
    "asturias": "dans les Asturies",
    "baleares": "aux Baléares",
    "canarias": "aux Canaries",
    "cantabria": "en Cantabrie",
    "castilla_la_mancha": "en Castille-La Manche",
    "castilla_leon": "en Castille-et-León",
    "catalunya": "en Catalogne",
    "ceuta": "à Ceuta",
    "comunidad_valenciana": "dans la Communauté valencienne",
    "extremadura": "en Estrémadure",
    "galicia": "en Galice",
    "la_rioja": "dans La Rioja",
    "madrid": "à Madrid",
    "melilla": "à Melilla",
    "murcia": "dans la région de Murcie",
    "navarra": "en Navarre",
    "pais_vasco": "au Pays basque",
}


def region_in(c, which):
    """"à Madrid" for region_in(c, "best"). c has <which>_id for best, worst
    (net salary, autónomo), cheapest and dearest (rental yield)."""
    name = c.get(which) or c.get(which + "_name")
    return REGIONS_IN.get(c[which + "_id"]) or f"dans la région {name}"


def net_salary_copy(c):
    amount, year = c["amount_eur"], c["calc_year"]
    if c["kind"] == "monthly":
        title = f"{amount} brut en net en Espagne\u00a0: {c['net_month']} par mois"
        h1 = f"{amount} brut par mois en net en Espagne\u00a0: {c['net_month']} ({year})"
        description = (f"{amount} brut par mois ({c['gross']} par an) font environ {c['net_month']} net en Espagne, "
                       f"après cotisations et IRPF. Calcul pour Madrid, comparaison par région.")
        answer = (f"{amount} brut par mois sur 12 versements, c’est {c['gross']} par an. En {year}, il vous reste environ "
                  f"{c['net_month']} net par mois.")
    else:
        title = f"{amount} brut par an en Espagne\u00a0: {c['net_month']} net par mois"
        h1 = f"{amount} brut par an en Espagne\u00a0: {c['net_month']} net par mois ({year})"
        description = (f"{amount} brut par an, c’est environ {c['net_month']} net par mois sur 12 versements, {c['payslip14']} "
                       f"sur 14 plus les pagas extra. Madrid, sans enfant, et par région.")
        answer = (f"Avec {amount} brut par an, il vous reste en {year} environ {c['net_month']} net par mois sur 12 versements, "
                  f"soit {c['net_year']} par an.")
    return {"h1": h1, "title": title, "description": description, "answer": answer,
            "faqs": net_salary_faqs(c)}


def net_salary_faqs(c):
    a = c["amount_eur"] + " brut par " + ("mois" if c["kind"] == "monthly" else "an")
    g = c["gross"]
    zero = "0\u00a0€"
    if abs(c["refund_value"]) < 1 and c["irpf"] == zero:
        refund = (f"Non, il n’y a rien à récupérer. Avec {g} brut par an à Madrid, aucun IRPF n’est retenu sur votre salaire et vous "
                  f"n’en devez pas non plus.")
    elif abs(c["refund_value"]) < 1:
        refund = (f"Le solde est presque nul. Avec {g} brut par an à Madrid, la retenue de l’année correspond presque exactement à "
                  f"l’impôt que vous devez.")
    elif c["refund_value"] > 0 and c["irpf"] == zero:
        refund = (f"Oui, probablement. Avec {g} brut par an à Madrid, vous ne devez pas d’IRPF, mais on vous en retient environ "
                  f"{c['refund']} sur l’année. La déclaration de revenus (Renta) vous les rend.")
    elif c["refund_value"] > 0:
        refund = (f"Probablement oui. Avec {g} brut par an, on vous retient un peu plus que l’impôt que vous devez. "
                  f"À Madrid, la déclaration de revenus (Renta) vous rend environ {c['refund']}.")
    else:
        refund = (f"Probablement pas. Avec {g} brut par an, on vous retient un peu moins que l’impôt que vous devez. "
                  f"À Madrid, prévoyez de payer environ {c['refund']} avec la déclaration de revenus (Renta).")
    # Low salaries owe no IRPF in most regions: there is no best one to name.
    untaxed = sum(row["irpf"] == zero for row in c["regions"])
    if untaxed == len(c["regions"]):
        region = f"C’est pareil partout\u00a0: avec {g} brut, vous ne payez d’IRPF dans aucune région et il vous reste {c['net_year']} net par an."
    elif c["best_net"] == c["ceuta_net"]:
        region = (f"Dans {untaxed} régions sur {len(c['regions'])}, vous ne payez pas du tout d’IRPF avec {g} brut\u00a0: il vous reste "
                  f"{c['best_net']} net par an. C’est {region_in(c, 'worst')} qu’il reste le moins ({c['worst_net']}). "
                  f"L’écart est de {c['spread']} par an.")
    else:
        region = (f"À Ceuta et à Melilla, où vous ne payez que 40\u00a0% de l’IRPF ({c['ceuta_net']} net par an). Parmi les autres "
                  f"régions, c’est {region_in(c, 'best')} qu’il reste le plus ({c['best_net']}) et {region_in(c, 'worst')} qu’il "
                  f"reste le moins ({c['worst_net']}). L’écart est de {c['spread']} par an.")
    return [
        (f"Combien font {a} en net en Espagne\u00a0?",
         f"Sur {g} brut par an, il reste {c['net_year']} net, soit environ {c['net_month']} par mois sur 12 versements. "
         f"Le calcul retire {c['ss']} de cotisations sociales et {c['irpf']} d’impôt sur le revenu (IRPF), selon les règles de "
         f"{c['calc_year']}, à Madrid, sans personne à charge et avec un contrat à durée indéterminée."),
        (f"Avec {g} brut par an, vaut-il mieux 12 ou 14 versements\u00a0?",
         f"Le total de l’année est le même. Sur 12 versements, chaque fiche de paie affiche {c['payslip12']} net. Sur 14, vous touchez "
         f"{c['payslip14']} les 12 mois ordinaires, plus deux mois supplémentaires (pagas extra) de {c['extra14']}, en général en juin et "
         f"en décembre."),
        (f"Dans quelle région paie-t-on le moins d’impôts avec {g} brut par an\u00a0?",
         region),
        (f"Avec {g} brut par an, la Renta donne-t-elle droit à un remboursement\u00a0?",
         refund + " Le résultat dépend de votre région et de votre famille\u00a0: faites le calcul pour votre cas dans le simulateur."),
    ]


def rental_yield_copy(c):
    price, year = c["amount_label"], c["calc_year"]
    return {
        "h1": f"Rendement locatif d’un appartement à {price} en Espagne ({year})",
        "title": f"Appartement à {price} en Espagne\u00a0: loyer et rendement",
        "description": (f"Appartement à {price}, loyer de {c['rent']} par mois\u00a0: {c['gross']} brut, environ {c['net_res']} net "
                        f"à Madrid. Loyer nécessaire pour un rendement de 4 à 8\u00a0%."),
        "answer": (f"Un appartement à {price}, loué {c['rent']} par mois, a un rendement brut de {c['gross']}. Après charges et impôt, "
                   f"il reste environ {c['net_res']} net à un résident à Madrid."
                   + (f" Pour atteindre 6\u00a0% brut, il faut un loyer de {c['rent6']} par mois." if c["rent6"] else "")),
        "faqs": rental_yield_faqs(c),
    }


def rental_yield_faqs(c):
    a = c["amount_label"]
    return [
        (f"Quel loyer faut-il pour un bon rendement avec un logement à {a}\u00a0?",
         "Loyers annuels = prix d’achat × rendement brut visé. Pour " + a + "\u00a0: " + "\u00a0; ".join(
             f"{t['rent']} par mois pour {t['label']}" for t in c["targets"])
         + ". Le rendement net est plus bas, car il faut encore retirer la vacance locative, l’IBI, la copropriété, l’assurance, "
           "l’entretien et l’impôt."),
        (f"Quel est le rendement net d’un logement à {a} en Espagne\u00a0?",
         f"Avec un loyer de {c['rent']} par mois ({c['gross']} brut), le rendement net est de {c['net_res']} pour un résident, de "
         f"{c['net_eu']} pour un non-résident qui vit dans l’UE ou l’EEE et de {c['net_non_eu']} pour un non-résident qui vit "
         f"ailleurs, imposé sur le loyer brut. Le calcul suppose un appartement ancien à Madrid, sans prêt, avec {c['ibi']} d’IBI par an, {c['community']} de "
         f"copropriété par mois, 5\u00a0% de vacance et 5\u00a0% d’entretien."),
        (f"Combien d’argent faut-il pour acheter un logement à {a} en Espagne\u00a0?",
         f"À Madrid et sans prêt, il faut {c['upfront']} au total, dont {c['tax_madrid']} d’ITP et environ {c['closing']} d’autres frais "
         f"d’achat. Selon la région, hors Ceuta et Melilla, le total va de {c['cheapest_upfront']} {region_in(c, 'cheapest')} à "
         f"{c['dearest_upfront']} {region_in(c, 'dearest')}, car les droits de mutation (ITP) changent d’une région à l’autre."),
        (f"Un rendement brut de {c['gross']} est-il bon en Espagne\u00a0?",
         f"C’est proche de la moyenne nationale, environ 5,5\u00a0% brut (Global Property Guide, 3e trimestre 2026). Après charges et impôt, "
         f"il reste {c['net_res']} net pour un logement à {a}. Comparez donc les logements sur leur rendement net, pas sur le chiffre "
         f"affiché dans l’annonce."),
    ]


def autonomo_copy(c):
    r, year = c["revenue"], c["calc_year"]
    if c["kind"] == "monthly":
        title = f"Autónomo en Espagne\u00a0: quel bénéfice pour {c['target']} net\u00a0?"
        h1 = f"Quel bénéfice faut-il à un autónomo pour gagner {c['target']} net par mois\u00a0? ({year})"
        answer = (f"Pour garder {c['target']} net par mois en {year}, un autónomo de Madrid qui paie la cotisation normale a besoin "
                  f"d’environ {r} de bénéfice par an ({c['revenue_month']} par mois). Il paie là-dessus {c['quota']} de cotisation par mois "
                  f"et {c['irpf']} d’IRPF par an.")
        description = (f"Pour {c['target']} net par mois, un autónomo a besoin d’environ {r} de bénéfice par an en Espagne. "
                       f"Avec cotisation, IRPF et tarifa plana.")
    else:
        title = f"Autónomo\u00a0: {r} de bénéfice, {c['net_month']} net par mois"
        h1 = f"Autónomo en Espagne avec {r} de bénéfice\u00a0: {c['net_month']} net par mois ({year})"
        answer = (f"Avec {r} de bénéfice par an, il reste en {year} environ {c['net_month']} net par mois ({c['net_year']} par an) à un "
                  f"autónomo de Madrid qui paie la cotisation normale. Le calcul retire {c['quota_year']} de cotisation et {c['irpf']} "
                  f"d’IRPF.")
        description = (f"Sur {r} de bénéfice par an, il reste à un autónomo environ {c['net_month']} par mois après cotisation et IRPF. "
                       f"Exemple à Madrid, avec ou sans tarifa plana.")
    return {"h1": h1, "title": title, "description": description, "answer": answer,
            "faqs": autonomo_faqs(c)}


def autonomo_faqs(c):
    r, y = c["revenue"], c["calc_year"]
    # Starts in lower case: both kinds of page put a few words in front.
    region_a = (f"à Ceuta et à Melilla\u00a0: les habitants n’y paient que 40\u00a0% de l’IRPF sur les revenus gagnés sur place ({c['ceuta_net']} net "
                f"par an avec {r} de bénéfice). Parmi les autres régions, c’est {region_in(c, 'best')} qu’il reste le plus "
                f"({c['best_net']}) et {region_in(c, 'worst')} qu’il reste le moins ({c['worst_net']}). L’écart est de {c['spread']} par an. "
                f"La cotisation d’autónomo est la même partout.")
    tp_a = (f"Pendant les 12 premiers mois, un nouvel autónomo paie le tarif réduit (tarifa plana) de 80\u00a0€ plus le supplément MEI, soit "
            f"environ 88,65\u00a0€ par mois. La cotisation de l’année passe ainsi de {c['quota_year']} à {c['tp_ss_year']}. Avec {r} de "
            f"bénéfice, il vous reste environ {c['tp_net_month']} net par mois au lieu de {c['net_month']}, soit {c['tp_gain_month']} de plus "
            f"par mois. Ensuite, la cotisation dépend de votre tranche.")
    if c["kind"] == "monthly":
        return [
            (f"Combien un autónomo doit-il gagner en Espagne pour garder {c['target']} net par mois\u00a0?",
             f"Environ {r} de bénéfice par an ({c['revenue_month']} par mois), c’est-à-dire recettes moins dépenses professionnelles, avant "
             f"cotisation et IRPF. Là-dessus, il paie {c['quota']} de cotisation par mois (tranche {c['bracket']}) et {c['irpf']} d’IRPF par an. "
             f"Calcul selon les règles de {y}, à Madrid, avec la cotisation normale et sans personne à charge."),
            (f"Combien faut-il facturer pour {c['target']} net par mois\u00a0?",
             f"Ajoutez vos dépenses professionnelles aux {c['revenue_month']} de bénéfice par mois, puis l’IVA si vous la facturez. Par exemple, "
             f"avec {c['example_costs']} de dépenses par mois, il faut facturer environ {c['example_invoice']} par mois hors IVA. "
             f"Le simulateur part du bénéfice\u00a0: retirez donc vos dépenses avant d’indiquer votre montant."),
            (f"Est-il plus facile d’atteindre {c['target']} net par mois avec la tarifa plana\u00a0?",
             f"Oui. Pendant les 12 premiers mois, {c['tp_needed']} de bénéfice par an suffisent ({c['tp_needed_month']} par mois). C’est "
             f"{c['tp_saving']} de moins que les {r} nécessaires avec la cotisation normale, car vous ne payez qu’environ 88,65\u00a0€ par mois "
             f"(80\u00a0€ plus le supplément MEI). À partir du 13e mois, la cotisation normale s’applique."),
            (f"Avec {r} de bénéfice, le net dépend-il de la région\u00a0?",
             "Oui. On paie le moins " + region_a),
        ]
    return [
        (f"Combien d’impôts paie un autónomo en Espagne avec {r} de bénéfice\u00a0?",
         f"À Madrid, avec {r} de bénéfice par an, un autónomo paie {c['quota_year']} de cotisation ({c['quota']} par mois, tranche "
         f"{c['bracket']}) et {c['irpf']} d’IRPF. En tout, {c['burden']}, soit {c['burden_rate']} du bénéfice (règles de {y}, cotisation "
         f"normale, sans personne à charge, 35\u00a0ans)."),
        (f"Que reste-t-il à un autónomo sur {r} de bénéfice par an\u00a0?",
         f"Environ {c['net_year']} par an, soit {c['net_month']} par mois, après cotisation et IRPF. Le bénéfice, ce sont ici les recettes "
         f"moins les dépenses professionnelles. L’IRPF se calcule sur {c['irpf_base']}, c’est-à-dire le bénéfice moins la cotisation et "
         f"moins une déduction forfaitaire de {c['irpf_deduction']}. L’abattement personnel de {c['personal_minimum']} réduit encore "
         f"l’impôt."),
        (f"Que change la tarifa plana avec {r} de bénéfice\u00a0?", tp_a),
        (f"Dans quelle région un autónomo paie-t-il le moins avec {r} de bénéfice\u00a0?",
         region_a[0].upper() + region_a[1:]),
    ]
