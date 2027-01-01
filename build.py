#!/usr/bin/env python3
"""
Build script for the Spanified static site (spanified.com).

Reads Jinja2 templates from templates/ and digest JSON files from data/digests/,
and renders a static site:

  - Static pages   -> repo root (index.html, subscribe.html, success.html,
                      confirm.html, unsubscribe.html)
  - Issue pages    -> archive/YYYY-MM-DD.html
  - Archive listing -> archive/index.html + archive/N.html (10 per page)
  - Sitemap        -> sitemap.xml
  - Podcast feed   -> podcast.xml (+ podcast/chapters/), episodes from data/podcast/

Usage: python3 build.py [--out dist] [--listmonk local] [--analytics on|off|auto]   (idempotent)

  Local dev against the dev Listmonk instead of prod:
    python3 build.py --listmonk local
  (endpoint + dev list UUID are picked automatically; override with
  --list-uuid / --<lang>-list-uuid or env LISTMONK_URL /
  LISTMONK_LIST_UUID / LISTMONK_<LANG>_LIST_UUID)
"""

import argparse
import calendar
import functools
import hashlib
import html
import json
import os
import re
import shutil
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from email.utils import format_datetime
from urllib.parse import quote
from zoneinfo import ZoneInfo

from jinja2 import Environment, FileSystemLoader, pass_context
from markupsafe import Markup

import lang_de
import lang_es
import lang_fr
import lang_ru

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(SCRIPT_DIR, "templates")
DATA_DIR = os.path.join(SCRIPT_DIR, "data", "digests")
ARTICLES_SRC_DIR = os.path.join(SCRIPT_DIR, "data", "articles")
# Translations live next to each source: data/digests_<lang>/ (same filenames
# and schema) and data/articles_<lang>/ (same filenames, slugs, frontmatter
# keys and directives). See lang_src_dir().
OUT_DIR = SCRIPT_DIR
ARCHIVE_DIR = os.path.join(OUT_DIR, "archive")
ARTICLES_DIR = os.path.join(OUT_DIR, "articles")

SITE_URL = "https://spanified.com"
PAGE_SIZE = 10
ARTICLES_PAGE_SIZE = 10

# Listmonk backend for the native subscribe form (templates/partials/
# subscribe-form.html renders these into action / l value).
# The form POSTs urlencoded natively to <base>/api/public/subscription
# (Listmonk public API, which also accepts form-encoded `l`). A Cloudflare
# Worker in front of the endpoint verifies the Turnstile token server-side
# and issues the post-success redirect (Listmonk itself returns JSON here).
# Default is prod; local dev builds pass --listmonk local (or LISTMONK_URL)
# so the browser talks to the dev instance instead of prod.
LISTMONK_PROD_URL = "https://newsletter.spanified.com"
LISTMONK_LOCAL_URL = "https://listmonk.dslab.fyi"
LISTMONK_PROD_LIST_UUID = "d4edf463-70a3-45e5-a964-a39b48c49b2d"
LISTMONK_LOCAL_LIST_UUID = "5dcb6e29-0181-4c55-b68a-705133b53e10"
# Spanish forms (lang=es, the /es/ pages) subscribe to their own list.
LISTMONK_PROD_ES_LIST_UUID = "dc4801f8-3282-46e2-bbf9-488baff41312"
LISTMONK_LOCAL_ES_LIST_UUID = "cc400145-5ebe-4a7c-98e1-b0a336250224"
# Russian forms (lang=ru, the /ru/ pages).
LISTMONK_PROD_RU_LIST_UUID = "71fba4cc-755a-4c39-b5a6-4be6ae6849e6"
LISTMONK_LOCAL_RU_LIST_UUID = ""  # dev list not created yet; empty = WARN, never another list
# German forms (lang=de, the /de/ pages).
LISTMONK_PROD_DE_LIST_UUID = "2ee2e322-2229-4622-b45e-adf41fd623fb"
LISTMONK_LOCAL_DE_LIST_UUID = ""  # dev list not created yet
# French forms (lang=fr, the /fr/ pages).
LISTMONK_PROD_FR_LIST_UUID = "75a673c3-5f39-4868-b4a8-1f4096782a57"
LISTMONK_LOCAL_FR_LIST_UUID = ""  # dev list not created yet

# Static pages rendered 1:1 from templates.
# Pages listed here are rendered to dist root. NOINDEX_PAGES are still
# rendered (linked from the site) but kept out of sitemap.xml.
NOINDEX_PAGES = {
    "success.html",
    "confirm.html",
    "unsubscribe.html",
    "search.html",
    "404.html",
}
STATIC_PAGES = [
    "index.html",
    "subscribe.html",
    "success.html",
    "confirm.html",
    "unsubscribe.html",
    "contact.html",
    "privacy.html",
    "cookies.html",
    "terms.html",
    "editor.html",
    "about.html",
    "search.html",
    "404.html",
]

# Pages written per language: templates/<lang>/<name> -> <out>/<lang>/<name>
# (served as /es/subscribe etc.): the subscribe flow, the privacy/terms/cookies
# pages it links to, and about/editor/contact. Their sitemap and hreflang
# status follows the English twin (NOINDEX_PAGES).
LANG_PAGES = [
    "subscribe.html",
    "confirm.html",
    "success.html",
    "unsubscribe.html",
    "privacy.html",
    "terms.html",
    "cookies.html",
    "about.html",
    "editor.html",
    "contact.html",
]

# Static assets copied verbatim into the output dir (hand-written pages,
# images, domain config, localized pages).
STATIC_COPY = [
    "CNAME",
    "robots.txt",
    "t.html",
    "es/t.html",  # Spanish twin of /t: Threads -> /es/subscribe
    "ru/t.html",  # Russian twin of /t: Threads -> /ru/subscribe
    "de/t.html",  # German twin of /t: Threads -> /de/subscribe
    "fr/t.html",  # French twin of /t: Threads -> /fr/subscribe
    "yt.html",
    "wa.html",
    "mail.html",
    "success.jpg",
    "confirm.jpg",
    "logo.jpg",
    "logo-30.webp",
    "logo-60.webp",
    "logo-90.webp",
    "favicon.ico",
    "favicon.svg",
    "favicon.png",
    "apple-touch-icon.png",
    "static",
]

# Category emoji — mirrors format_email.py in spain-news-en.
CATEGORY_EMOJI = {
    "property": "🏠",
    "economy": "💰",
    "politics": "🏛️",
    "work": "👥",
    "visa": "📋",
    "health": "🏥",
    "migration": "🌍",
    "taxes": "📊",
    "events": "📅",
    "housing": "🏘️",
    "culture": "🎭",
    "science": "🔬",
    "regions": "📍",
}
# Display names that are not simply the slug ("economy" -> "Economy"); keys of STRINGS.
CATEGORY_NAMES = {"science": "Science & nature", "regions": "Around Spain"}
# What "Get {name} news in your inbox" says when the display name does not fit there.
CATEGORY_INLINE = {"regions": "regional"}
DEFAULT_EMOJI = "📰"

# SEO meta titles + descriptions per category (from SEO review, 2026-09-14).
CATEGORY_META = {
    "economy": ("Spain Economy News: Inflation, Jobs & GDP — Spanified", "Spain economy explained for expats: GDP growth, inflation, salaries and Bank of Spain data. Track the numbers that hit your prices and savings."),
    "politics": ("Spanish Politics News: Laws & Elections — Spanified", "Spanish politics without the noise: coalition deals, regional elections, new laws and EU relations. What Madrid decides, explained for residents."),
    "work": ("Jobs in Spain: Workers' Rights, SMI & Hiring — Spanified", "Jobs and labour in Spain: hiring trends, minimum wage (SMI), workers' rights, strikes and workplace reforms. Essential reading for workers."),
    "property": ("Spanish Property: Prices, Mortgages & Rent Caps — Spanified", "Spanish property news in English: house prices by region, rental caps, housing laws and mortgage trends. For buyers, renters and landlords."),
    "events": ("Events in Spain: Holidays, Festivals & Strikes — Spanified", "What's on in Spain: national holidays, festivals, strikes affecting travel, and major cultural moments. Daily life in the country, in brief."),
    "health": ("Healthcare in Spain: SNS News & Waiting Lists — Spanified", "Healthcare in Spain explained: public system (SNS) updates, waiting lists, new treatments and health alerts. Practical news for residents."),
    "taxes": ("Spanish Taxes: IRPF, Renta & Deadlines Explained — Spanified", "Spanish taxes without tears: IRPF brackets, renta and modelo 720 deadlines, deductions and Hacienda reforms. What you owe and when."),
    "visa": ("Spain Visas & Residency: Nomad, NIE & TIE — Spanified", "Visas and residency in Spain: digital nomad permit, Beckham Law, NIE/TIE procedures and immigration rules. The paperwork side, decoded."),
    "housing": ("Renting in Spain: Tenant Rights & Rental Prices — Spanified", "Renting and housing access in Spain: rental prices, tenant rights (LAU), evictions and regional housing plans. What protects you as a tenant."),
    "migration": ("Spain Migration: Arrivals, Policy & Integration — Spanified", "Migration and life between countries: arrivals data, integration policies, consular services and stories of people moving to and from Spain."),
    "culture": ("Spanish Culture News: Film, Books & Heritage — Spanified", "Spanish culture news in English: film, music, books, museums, archaeology, food and festivals. The stories people in Spain talk about."),
    "science": ("Science & Nature News from Spain — Spanified", "Science and nature in Spain: discoveries by Spanish researchers, space, wildlife, protected areas, the sea and climate. Explained in plain English."),
    "regions": ("Around Spain: Stories from Every Region — Spanified", "News from across Spain, from Galicia to the Canary Islands: local projects, traditions and discoveries the national headlines often miss."),
}

# Unique SEO descriptions per category (2-3 sentences each).
CATEGORY_DESCRIPTIONS = {
    "economy": "Spain's economy in plain English: GDP growth, inflation, jobs data, EU funds, and what the Bank of Spain actually says. We track the numbers that affect prices, salaries, and savings — without the jargon.",
    "politics": "Spanish politics without the noise: coalition deals, regional elections, new laws, and EU relations. Short summaries of what was decided in Madrid — and what it means for people living in Spain.",
    "work": "Jobs and labour in Spain: hiring trends, workers' rights, minimum wage (SMI), strikes, and workplace reforms. Essential reading if you work here or plan to.",
    "property": "Spanish property market in English: house prices by region, rental caps, new housing laws, and mortgage trends. For buyers, renters, and landlords watching Spain's bricks.",
    "events": "What's on in Spain: national holidays, festivals, strikes affecting travel, and major cultural and sporting moments. The day-to-day life of the country, in brief.",
    "health": "Healthcare in Spain explained: public system (SNS) updates, waiting lists, new treatments, and public-health alerts. Practical news for residents and newcomers alike.",
    "taxes": "Spanish taxes without tears: IRPF brackets, deadlines (renta, modelo 720), deductions, and reforms from Hacienda. What you owe, when, and what changed this year.",
    "visa": "Visas and residency in Spain: digital nomad permits, Beckham Law, NIE/TIE procedures, and immigration rule changes. The paperwork side of Spanish life, decoded.",
    "housing": "Renting and housing access in Spain: rental prices, tenant rights (LAU), evictions data, and regional housing plans. Where the market is going — and what protects you as a tenant.",
    "migration": "Migration and life between countries: arrivals data, integration policies, consular services, and stories of people moving to and from Spain. The human side of the statistics.",
    "culture": "Spanish culture in plain English: film, music, books, museums, archaeology, food, festivals and traditions. The side of the country that has nothing to do with taxes.",
    "science": "Science and nature in Spain: what researchers here discover, plus space, wildlife, protected areas, the sea and the climate. Explained without jargon.",
    "regions": "Stories from every corner of Spain, from Galicia to the Canary Islands: local projects, traditions, discoveries and places that change. Often missed by the national headlines.",
}


# --- i18n -------------------------------------------------------------------
# English lives at /, every other language under /<code>/ with the same slugs.
# LANGS below is the registry; one mechanism serves every language in it:
#
#   * Shared templates render with page_lang="<code>". base.html sets
#     <html lang>, og:locale and the footer from it; the cookie banner,
#     subscribe form and Listmonk list follow it too.
#   * UI strings: gettext-style, the English text is the key. Templates call
#     {{ t("Share:") }} or {{ t("{n} news", n=count) }}; Python calls
#     tr(lang, "Share:"). Translations are STRINGS in lang_<code>.py. A value
#     may be a dict of plural forms picked by `n` (see plural() there). A
#     missing or None value falls back to English and is listed per language
#     in a WARN at the end of the build. lang_copy() does the same for longer
#     copy (category meta, FAQs, amount-page sentences).
#   * Links: {{ lang_url("/category/economy") }} / localize(lang, path) give
#     the twin in the page's language when TWIN_PATHS has it, else the English
#     path. TWIN_PATHS[lang] holds the English paths whose twin is built; the
#     build registers each digest, article, category... it is going to render.
#   * "Built" and "indexable" are separate: a language's `noindex` prefixes
#     (and NOINDEX_PAGES) keep pages out of hreflang, og:locale:alternate and
#     sitemap.xml and give them robots noindex, while links and the language
#     switcher still reach them. See indexable() and alternates().
#   * Browser JS picks its dictionary by <html lang>: static/js/calc-i18n.js.
#
# To add a language: write lang_<code>.py (copy lang_ru.py's names), add an
# entry here, then the content files; whatever is missing falls back to English
# or is not built. README.md lists them.

NBSP = "\u00a0"


@dataclass(frozen=True)
class Language:
    """One language of the site: where its pages live, how it writes dates and
    numbers, and what it leaves out. The defaults are the English ones."""
    code: str
    name: str  # native name (language switcher)
    english_name: str  # build log, llms.txt
    og_locale: str
    copy: object = None  # the lang_<code>.py module; None = English, the source
    # English path prefixes whose pages are built but not indexed in this language.
    noindex: tuple = ()
    # The videos and the podcast are in English. False leaves out every embed,
    # player, feed link and their JSON-LD.
    english_media: bool = True
    long_date: str = "{month} {d}, {y}"
    short_day: str = "{month} {d}"
    first_day: str = "1"  # the day number of the 1st: French "1er mars"
    semicolon: str = "; "  # between stories in a description: French puts a space before
    thousands: str = ","
    decimal: str = "."
    money: str = "€{n}"
    percent: str = "{n}%"
    points: str = "{n} pp"  # percentage points
    per_month: str = "{amount}/mo"
    # German writes nouns with a capital letter inside a sentence too.
    capital_nouns: bool = False
    # Listmonk list UUID per --listmonk mode.
    list_uuids: tuple = ("", "")  # (prod, local)

    @property
    def label(self):
        return self.code.upper()

    @property
    def dir(self):
        """Output/URL directory with a trailing slash: "" or "es/"."""
        return "" if self.copy is None else f"{self.code}/"

    def mid_sentence(self, name):
        """A category name inside a sentence: "economy", but "Wirtschaft"."""
        return name if self.capital_nouns else name[:1].lower() + name[1:]

    @property
    def months(self):
        return self.copy.MONTHS if self.copy else list(calendar.month_name)[1:]

    @property
    def months_short(self):
        return self.copy.MONTHS_SHORT if self.copy else list(calendar.month_abbr)[1:]


# Pages made of digest stories: editions, archive lists, categories.
DIGEST_PAGES = ("/archive/", "/category/")

# The order is the order of the language switcher and of the hreflang links.
LANGS = {lang.code: lang for lang in (
    Language("en", "English", "English", "en_GB",
             list_uuids=(LISTMONK_PROD_LIST_UUID, LISTMONK_LOCAL_LIST_UUID)),
    Language("es", "Español", "Spanish", "es_ES", copy=lang_es,
             long_date="{d} de {month} de {y}", short_day="{d} {month}",
             thousands=".", decimal=",", money="{n}" + NBSP + "€", percent="{n}" + NBSP + "%",
             points="{n}" + NBSP + "p. p.", per_month="{amount}/mes",
             list_uuids=(LISTMONK_PROD_ES_LIST_UUID, LISTMONK_LOCAL_ES_LIST_UUID)),
    Language("ru", "Русский", "Russian", "ru_RU", copy=lang_ru,
             # The digests are an unedited translation: readable, linked, not indexed.
             # Drop this line to open them to search engines, hreflang and the sitemap.
             noindex=DIGEST_PAGES,
             english_media=False,
             long_date="{d} {month} {y} года", short_day="{d} {month}",
             thousands=NBSP, decimal=",", money="{n}" + NBSP + "€",
             points="{n}" + NBSP + "п. п.", per_month="{amount}/мес.",
             list_uuids=(LISTMONK_PROD_RU_LIST_UUID, LISTMONK_LOCAL_RU_LIST_UUID)),
    Language("de", "Deutsch", "German", "de_DE", copy=lang_de, capital_nouns=True,
             noindex=DIGEST_PAGES,  # as in Russian: an unedited translation
             english_media=False,
             long_date="{d}. {month} {y}", short_day="{d}. {month}",
             thousands=".", decimal=",", money="{n}" + NBSP + "€", percent="{n}" + NBSP + "%",
             points="{n}" + NBSP + "%-Punkte", per_month="{amount}/Monat",
             list_uuids=(LISTMONK_PROD_DE_LIST_UUID, LISTMONK_LOCAL_DE_LIST_UUID)),
    Language("fr", "Français", "French", "fr_FR", copy=lang_fr,
             # Editions and archive lists stay out of the index for now; categories are open.
             noindex=("/archive/",),
             english_media=False,
             long_date="{d} {month} {y}", short_day="{d} {month}", first_day="1er",
             semicolon=NBSP + "; ",
             thousands=NBSP, decimal=",", money="{n}" + NBSP + "€", percent="{n}" + NBSP + "%",
             points="{n}" + NBSP + "pt", per_month="{amount}/mois",
             list_uuids=(LISTMONK_PROD_FR_LIST_UUID, LISTMONK_LOCAL_FR_LIST_UUID)),
)}
# Every language but English, the source.
TWIN_LANGS = [code for code in LANGS if code != "en"]


def lang_src_dir(english_dir, lang):
    """data/digests -> data/digests_es: where a language keeps its translations."""
    return english_dir if lang == "en" else f"{english_dir}_{lang}"


def lang_pages(lang):
    """The LANG_PAGES that have a template in `lang`."""
    return [name for name in LANG_PAGES if os.path.isfile(os.path.join(TEMPLATES_DIR, lang, name))]


# {lang: English paths (e.g. "/archive/2026-11-23", "/archive/", "/category/work")
# whose twin in that language is built}. Starts with the home page and the
# per-language static pages; main() registers what it renders from data.
TWIN_PATHS = {lang: {"/"} | {"/" + name[:-len(".html")] for name in lang_pages(lang)} for lang in TWIN_LANGS}
# English paths that are noindex in every language.
NOINDEX_PATHS = {"/" + name[:-len(".html")] for name in NOINDEX_PAGES}

_untranslated = defaultdict(set)  # {lang: missing keys}


def tr(lang, text, **kw):
    """Translate an English UI string (the key) for `lang`, then format it.

    A dict value holds plural forms, picked by the `n` argument."""
    copy = LANGS[lang].copy
    out = text
    if copy is not None:
        out = copy.STRINGS.get(text)
        if isinstance(out, dict):
            out = out.get(copy.plural(kw.get("n")))
        if not out:
            _untranslated[lang].add(text)
            out = text
    return out.format(**kw) if kw else out


def lang_copy(lang, name, english):
    """`name` from lang_<code>.py (a dict, list or function), or `english`.

    A missing value, or a missing entry of a dict, falls back to English and is
    reported like an untranslated string."""
    copy = LANGS[lang].copy
    if copy is None:
        return english
    value = getattr(copy, name, None)
    if not value:
        _untranslated[lang].add(name)
        return english
    if isinstance(value, dict):
        _untranslated[lang].update(f"{name}[{key}]" for key in english if not value.get(key))
        return {**english, **{key: v for key, v in value.items() if v}}
    return value


def has_twin(lang, path):
    """Whether the English `path` exists in `lang`."""
    return lang == "en" or path in TWIN_PATHS[lang]


def noindex(lang, path):
    """Whether the page at English `path` is kept out of search engines in `lang`."""
    return path in NOINDEX_PATHS or path.startswith(LANGS[lang].noindex)


def indexable(lang, path):
    return has_twin(lang, path) and not noindex(lang, path)


def localize(lang, path):
    """The twin of an English site path in `lang`, when built, else the path."""
    return lang_path(lang, path) if has_twin(lang, path.split("#", 1)[0]) else path


_INTERNAL_HREF_RE = re.compile(r'href="(/(?!/)[^"]*)"')


def localize_links(lang, html_text):
    """localize() every internal href="/..." in rendered HTML (article
    bodies, FAQ answers): translated pages link the twins in their language."""
    if lang == "en":
        return html_text
    return _INTERNAL_HREF_RE.sub(lambda m: f'href="{localize(lang, m.group(1))}"', html_text)


def alternates(lang, path):
    """Language versions of a page for hreflang: [(Language, absolute URL)].

    `path` is the English path, `lang` the language being rendered. Only
    indexable versions are named; a noindex page, or one without an indexable
    twin, gets none. The same list drives og:locale:alternate and the sitemap."""
    if not path or not indexable(lang, path):
        return []
    langs = [code for code in LANGS if indexable(code, path)]
    return [(LANGS[code], SITE_URL + lang_path(code, path)) for code in langs] if len(langs) > 1 else []


def language_links(lang, path=None):
    """Data of the language switcher, one dict per language in LANGS order.

    `href` is the page's twin when that language has one (indexed or not), else
    that language's home. `path` is the page's English path; pages without one
    (search, 404) link the homes."""
    links = []
    for code, language in LANGS.items():
        target = path if path and has_twin(code, path) else "/"
        links.append({"code": code, "label": language.label, "name": language.name,
                      "href": lang_path(code, target), "current": code == lang})
    return links


# Social accounts per language: each edition has its own. Templates read the
# current page's set via socials() (partials/social.html, the success pages).
# A language without an entry shows no social links at all.
SOCIALS = {
    "en": {
        "threads": "https://www.threads.com/@spaindaily",
        "reddit": "https://www.reddit.com/r/SpainDaily/",
        "facebook": "https://www.facebook.com/spanified",
    },
    "es": {
        "threads": "https://www.threads.com/@spaindailyes",
        "reddit": "https://www.reddit.com/r/EspanaAlDia/",
        "facebook": "https://www.facebook.com/spaindailyes",
    },
    "ru": {
        "threads": "https://www.threads.com/@glavnoe_es",
        "reddit": "https://www.reddit.com/r/SpainDailyRu/",
        "telegram": "https://t.me/Glavnoe_ES",
        "facebook": "https://www.facebook.com/glavnoees",
    },
    "de": {
        "reddit": "https://www.reddit.com/r/SpanienAmMorgen/",
        "facebook": "https://www.facebook.com/spanienammorgen",
    },
}


def alphabetical(options_html):
    """Sort a block of <option> lines by their (translated) labels: word by
    word, ignoring case and accents. Templates list regions in English order."""
    def key(option):
        label = unicodedata.normalize("NFD", re.sub(r"<[^>]+>", "", option).casefold())
        return re.findall(r"\w+", "".join(ch for ch in label if not unicodedata.combining(ch)))
    return Markup("\n".join(sorted((line for line in options_html.splitlines() if line.strip()), key=key)))


def register_i18n(env):
    """Expose the i18n helpers to templates. All read page_lang; t() and
    lang_url() also take an explicit lang= (the subscribe form)."""
    def page(ctx):
        return ctx.get("page_lang") or "en"

    env.globals.update(
        t=pass_context(lambda ctx, text, lang=None, **kw: tr(lang or page(ctx), text, **kw)),
        lang_url=pass_context(lambda ctx, path, lang=None: localize(lang or page(ctx), path)),
        socials=pass_context(lambda ctx: SOCIALS.get(page(ctx), {})),
        followers=pass_context(lambda ctx: load_social_stats().get(page(ctx), {})),
        num=pass_context(lambda ctx, x, digits=0: number(x, digits, page(ctx))),
        site_lang=pass_context(lambda ctx: LANGS[page(ctx)]),
        alternates=pass_context(lambda ctx, path: alternates(page(ctx), path)),
        language_links=pass_context(lambda ctx, path=None: language_links(page(ctx), path)),
        noindex=pass_context(lambda ctx, path: bool(path) and path.startswith(LANGS[page(ctx)].noindex)),
    )
    env.filters["alphabetical"] = alphabetical
    env.filters["category_key"] = category_key


def display_date(date_str, lang="en"):
    """Long date in the page language: 'September 10, 2026' / '10 de septiembre de 2026'."""
    return _format_day(date_str, LANGS[lang].long_date, LANGS[lang].months, LANGS[lang].first_day)


def short_day(date_str, lang="en"):
    """'2026-09-10' -> 'Sep 10' / '10 sept'."""
    return _format_day(date_str, LANGS[lang].short_day, LANGS[lang].months_short, LANGS[lang].first_day)


def _format_day(date_str, pattern, months, first_day="1"):
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
    except (ValueError, TypeError):
        return date_str
    return pattern.format(d=first_day if dt.day == 1 else dt.day, month=months[dt.month - 1], y=dt.year)


def number(x, digits=0, lang="en"):
    """1234.5 -> '1,234.5' (en) / '1.234,5' (es) / '1 234,5' (ru, no-break space)."""
    language = LANGS[lang]
    return f"{x:,.{digits}f}".translate(str.maketrans({",": language.thousands, ".": language.decimal}))


def mercadona_line(date_str, lang="en"):
    """Weekend Mercadona reminder, keyed to the edition's own date."""
    try:
        weekday = datetime.strptime(date_str, "%Y-%m-%d").weekday()
    except (ValueError, TypeError):
        return None
    if weekday == 5:  # Saturday
        return {
            "title": tr(lang, "Mercadona is closed tomorrow"),
            "note": tr(lang, "Most supermarkets in Spain shut on Sundays. If the fridge is looking empty, shop today."),
        }
    if weekday == 6:  # Sunday
        return {
            "title": tr(lang, "Mercadona is closed today"),
            "note": tr(lang, "Corner shops, petrol-station stores and some city-centre supermarkets stay open."),
        }
    return None


def category_key(slug):
    """English display name of a category slug, the key of its translations."""
    slug = (slug or "news").lower()
    return CATEGORY_NAMES.get(slug, slug.capitalize())


def category_name(slug, lang="en"):
    """Display name of a category slug: 'economy' -> 'Economy' / 'Economía'."""
    return tr(lang, category_key(slug))


def top_categories(items, n=3, lang="en"):
    """Most frequent categories as display strings, e.g. '💰 Economy'."""
    counts = Counter(item.get("category", "") for item in items)
    result = []
    for category, _ in counts.most_common(n):
        if not category:
            continue
        emoji = CATEGORY_EMOJI.get(category, DEFAULT_EMOJI)
        result.append(f"{emoji} {category_name(category, lang)}")
    return result


def load_digests(lang="en"):
    """Load and sort (newest first) all digest JSON files of a language
    (data/digests/, data/digests_<lang>/)."""
    data_dir = lang_src_dir(DATA_DIR, lang)
    digests = []
    if os.path.isdir(data_dir):
        for filename in sorted(os.listdir(data_dir)):
            if not filename.endswith(".json"):
                continue
            path = os.path.join(data_dir, filename)
            try:
                with open(path, encoding="utf-8") as fh:
                    data = json.load(fh)
            except (OSError, json.JSONDecodeError) as exc:
                print(f"WARN: skipping {filename}: {exc}", file=sys.stderr)
                continue
            date = data.get("date") or filename[:-5]
            data["date"] = date
            digests.append(data)
    digests.sort(key=lambda d: d.get("date", ""), reverse=True)
    return digests


def digest_context(data, lang="en", title_subject=True):
    """Normalize a digest dict into the context passed to digest.html.

    With lang="es" (data/digests_es) the page lives at /es/archive/<date>.
    A translated digest without a headline shows its email subject instead.
    `title_subject=False` keeps the subject out of the meta title: older
    translated subjects are taglines ("España hoy. Brevemente."), so
    the title leads with the top story, as the English twin does.
    """
    items = data.get("items", [])
    date = data.get("date", "")
    subject = (data.get("subject") or "").strip()
    headline = (data.get("headline") or data.get("variant")
                or (subject if lang != "en" else "") or tr(lang, "Spain Daily Digest"))
    words = len(headline.split()) + sum(
        len((i.get("title", "") + " " + i.get("body", "")).split()) for i in items
    )
    tag_cats = [category_name(c, lang) for c in dict.fromkeys(
        i.get("category", "") for i in items if i.get("category"))][:3]
    return {
        "lang": lang,
        "date": date,
        "date_display": display_date(date, lang),
        "headline": headline,
        "title": digest_title(items, subject if title_subject else None) or headline,
        "stories": items,
        "mercadona": mercadona_line(date, lang),
        "story_count": len(items),
        "top_categories": top_categories(items, lang=lang),
        "url": lang_path(lang, f"/archive/{date}"),
        "subject": subject,
        "title_subject": subject if title_subject else "",
        "meta_title": digest_meta_title(date, items, subject if title_subject else None, lang=lang),
        "meta_description": digest_meta_description(date, headline, items, lang=lang),
        "word_count": words,
        "tag_categories": tag_cats,
    }


def lang_path(lang, path):
    """Path of a page built in `lang`: '/archive/' -> '/es/archive/' for es.

    Unlike localize(), this does not check TWIN_PATHS: use it for the URL of
    the page being rendered, not for links to other pages."""
    return f"/{LANGS[lang].dir}{path[1:]}"


def digest_title(items, subject=None):
    """What an edition is called: its email subject, else its top story title."""
    return (subject or "").strip() or next(
        (i["title"].strip() for i in items if i.get("title")), "")


def digest_meta_title(date, items, subject=None, dated=False, lang="en"):
    """Story-first title: '<email subject> | Spain News in English'.

    Leads with the edition's email subject (written to summarize the day's
    main stories) and the evergreen query expats search for. The date is in
    the URL, H1, description and datePublished, so it is left out unless
    `dated` is set (see `dedupe_digest_titles`). Older digests without
    a subject fall back to the top story title plus the date. The lead is
    never shortened, even when the whole title runs long.
    """
    day = short_day(date, lang)
    top = digest_title(items, subject)
    if (subject or "").strip():
        suffix = tr(lang, "Spain News in English, {day}", day=day) if dated else tr(lang, "Spain News in English")
    else:
        suffix = tr(lang, "Spain News {day}", day=day)
    if not top:
        return tr(lang, "Spain News {day}, {year} | Spain Daily Digest", day=day, year=date[:4])
    return f"{top} | {suffix}"


def dedupe_digest_titles(digests):
    """Add the date to titles whose subject repeats another edition's.

    Without the date the subject is all that tells digest titles apart, and
    recurring stories can produce the same subject twice.
    """
    counts = Counter(d["title_subject"].lower() for d in digests if d.get("title_subject"))
    for d in digests:
        if d.get("title_subject") and counts[d["title_subject"].lower()] > 1:
            d["meta_title"] = digest_meta_title(
                d["date"], d["stories"], d["title_subject"], dated=True, lang=d.get("lang", "en"))
    return digests


def digest_meta_description(date, headline, items, lang="en"):
    """Unique per-day description built from the day's story titles.

    The headline is a rotating tagline ('Spain today. Briefly.'), so it is
    not used. Stories are added in order, skipping any that would not fit in
    ~155 chars (Google shows that much whole in the snippet); when room is
    left, the count of the other stories closes it.
    """
    titles = [i.get("title", "").strip().rstrip(".") for i in items]
    titles = [t for t in titles if t]
    if not titles:
        return tr(lang, "Spain Daily Digest for {date} — the day's top news from Spain, summarized in English.", date=date)
    desc = tr(lang, "Spain news, {date}: {title}", date=display_date(date, lang), title=titles[0])
    used = 1
    sep = LANGS[lang].semicolon
    for t in titles[1:]:
        if len(desc) + len(t) + len(sep) <= 157:
            desc += sep + t
            used += 1
    rest = len(titles) - used
    more = tr(lang, "; plus {n} more stories", n=rest) if rest > 1 else ""
    if more and len(desc) + len(more) <= 157:
        desc += more
    return desc if len(desc) <= 157 else desc[:154].rsplit(" ", 1)[0] + "…"


def archive_url(page, lang="en"):
    return lang_path(lang, "/archive/" if page == 1 else f"/archive/{page}")


def pagination(page, total_pages, lang="en"):
    # Compact window: current + up to 2 neighbours each side (max 5 numbers).
    # Near the edges the window shifts so it stays full when possible.
    start = min(max(page - 2, 1), max(total_pages - 4, 1))
    end = min(start + 4, total_pages)
    return {
        "current": page,
        "total_pages": total_pages,
        "first_url": archive_url(1, lang),
        "prev_url": archive_url(page - 1, lang) if page > 1 else None,
        "next_url": archive_url(page + 1, lang) if page < total_pages else None,
        "pages": [
            {"number": p, "url": archive_url(p, lang), "current": p == page}
            for p in range(start, end + 1)
        ],
    }


def articles_url(page):
    if page == 1:
        return "/articles/"
    return f"/articles/{page}"


def articles_pagination(page, total_pages, lang="en"):
    start = min(max(page - 2, 1), max(total_pages - 4, 1))
    end = min(start + 4, total_pages)
    url = lambda p: lang_path(lang, articles_url(p))
    return {
        "current": page,
        "total_pages": total_pages,
        "first_url": url(1),
        "prev_url": url(page - 1) if page > 1 else None,
        "next_url": url(page + 1) if page < total_pages else None,
        "pages": [
            {"number": p, "url": url(p), "current": p == page}
            for p in range(start, end + 1)
        ],
    }


def parse_article_file(path):
    """Parse data/articles/*.md with --- frontmatter --- + markdown body."""
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    meta = {}
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            front = text[3:end].strip().strip("-\n")
            body = text[end + 4:].lstrip("\n")
            for line in front.splitlines():
                if ":" not in line:
                    continue
                key, value = line.split(":", 1)
                meta[key.strip()] = value.strip()
    return meta, body


def article_inline_md(s):
    """Escape + inline markdown (bold, italic, links) -> HTML.

    Shared by the article body converter and the FAQ answer parser, so
    **bold** and links work identically in body text and FAQ answers.
    """
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)

    def _link(m):
        text, url = m.group(1), m.group(2)
        if url.startswith("http://") or url.startswith("https://"):
            return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
        return f'<a href="{url}">{text}</a>'

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link, s)
    return s


def inline_md_plain(s):
    """Inline markdown -> plain text: [label](url) becomes label, ** and *
    markers drop. For JSON-LD text, which must carry no markup or URLs
    (a raw "(/calculators/x)" there is also an unlocalized link on /es/)."""
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    return re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", s)


# "300 000 €", "1 000–6 000 €", "80 m²": glue digit groups and units with
# no-break spaces so a narrow column never strands "000 €" on its own line.
_NBSP_THOUSANDS_RE = re.compile(r"(?<=\d) (?=\d{3}(?!\d))")
_NBSP_UNIT_RE = re.compile(r"(?<=\d) (?=(?:€|%|m²|km)(?!\w))")
_HTML_TAG_SPLIT_RE = re.compile(r"(<[^>]*>)")


def nbsp_numbers(html_text):
    """Apply the number no-break rules to text only, never inside tags."""
    parts = _HTML_TAG_SPLIT_RE.split(html_text)
    for i in range(0, len(parts), 2):
        parts[i] = _NBSP_UNIT_RE.sub(" ", _NBSP_THOUSANDS_RE.sub(" ", parts[i]))
    return "".join(parts)


ARTICLE_FIGURE_RE = re.compile(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$')
# "::: graphic <name>" on its own line -> the hand-written HTML partial
# templates/partials/article-graphics/<article-slug>/<name>.html, inlined as is.
ARTICLE_GRAPHIC_RE = re.compile(r"^:::\s*graphic\s+([a-z0-9][a-z0-9-]*)$")
ARTICLE_GRAPHICS_DIR = os.path.join(TEMPLATES_DIR, "partials", "article-graphics")


def article_graphic_html(slug, name, lang="en"):
    """Read an article's HTML graphic partial; warn and return "" if missing.

    Translated pages use the copy <slug>/<lang>/<name>.html (same markup,
    translated text); a missing copy warns and falls back to the English one.
    Partials of an article listed in ARTICLE_GRAPHIC_DATA are Jinja templates
    rendered with that article's data (in `lang`) as `d`; all others are
    inlined as is."""
    path = os.path.join(ARTICLE_GRAPHICS_DIR, slug or "", f"{name}.html")
    if lang != "en":
        translated = os.path.join(ARTICLE_GRAPHICS_DIR, slug or "", lang, f"{name}.html")
        if os.path.isfile(translated):
            path = translated
        else:
            print(f"WARN: no {LANGS[lang].english_name} article graphic, using English: {translated}", file=sys.stderr)
    try:
        with open(path, encoding="utf-8") as f:
            source = f.read()
    except OSError:
        print(f"WARN: article graphic not found: {path}", file=sys.stderr)
        return ""
    loader = ARTICLE_GRAPHIC_DATA.get(slug or "")
    if loader is None:
        return source.strip()
    env = Environment(autoescape=True, trim_blocks=True, lstrip_blocks=True)
    env.filters["md"] = lambda s: Markup(article_inline_md(s or ""))
    env.globals["js_version"] = js_version()
    return env.from_string(source).render(d=loader(lang)).strip()


# Spain general election, 29 Nov 2026: curated promises with feasibility
# ratings, translated from the research. data/election-2026/meta.json holds
# the scale, topics and parties; items/<party>.json the promises, each keyed
# by its index `i` in the research files.
ELECTION_2026_DIR = os.path.join(SCRIPT_DIR, "data", "election-2026")
ELECTION_RATINGS = "ABCDV"
_election_cache = None  # {lang: data}


def _election_overlay(meta, raw_by_party, lang):
    """Swap the English text of the election data for the translated one, in place.

    data/election-2026/<lang>/ holds only the translated text: meta.json (rating,
    chance, need, topic and approach labels; per-party bloc and notes) and
    items/<party>.json ([{i, title, detail, c, ref, pos?, neg?, s: [titles]}]).
    Ratings, numbers and URLs always come from the English files. The build
    fails when a promise or source has no translation or the shapes differ."""
    lang_dir = os.path.join(ELECTION_2026_DIR, lang)
    with open(os.path.join(lang_dir, "meta.json"), encoding="utf-8") as fh:
        text = json.load(fh)
    for r in meta["ratings"]:
        r.update(text["ratings"][r["key"]])
    if set(text["chances"]) != set(meta["chances"]) or set(text["needs"]) != set(meta["needs"]):
        raise ValueError(f"election {lang}/meta.json: chances/needs keys differ from meta.json")
    meta["chances"], meta["needs"] = text["chances"], text["needs"]
    for t in meta["topics"]:
        t["label"] = text["topics"][t["key"]]
    for key, rows in meta["approaches"].items():
        labels = text["approaches"][key]
        if len(labels) != len(rows):
            raise ValueError(f"election {lang}/meta.json: approaches for {key} need {len(rows)} labels")
        for row, label in zip(rows, labels):
            row["label"] = label
    for party in meta["parties"]:
        party.update(text["parties"][party["key"]])
        with open(os.path.join(lang_dir, "items", f"{party['key']}.json"), encoding="utf-8") as fh:
            tr_by_i = {it["i"]: it for it in json.load(fh)}
        raw = raw_by_party[party["key"]]
        if set(tr_by_i) != {it["i"] for it in raw}:
            raise ValueError(f"election {lang}/items/{party['key']}.json: promises differ from the English file")
        for it in raw:
            t = tr_by_i[it["i"]]
            if len(t["s"]) != len(it["s"]) or any(bool(t.get(f)) != bool(it.get(f)) for f in ("pos", "neg")):
                raise ValueError(f"election {lang} item {party['key']}#{it['i']}: sources or pros/cons differ from English")
            for field in ("title", "detail", "c", "ref", "pos", "neg"):
                if it.get(field):
                    it[field] = t[field]
            it["s"] = [dict(src, t=title) for src, title in zip(it["s"], t["s"])]


def load_election_2026(lang="en"):
    """Load and validate the election data; the build fails on bad data.

    Other languages give the same promises, ratings and numbers with the
    translated text (see _election_overlay); a language without a complete
    data/election-2026/<lang>/ keeps the English text."""
    global _election_cache
    if _election_cache is None:
        _election_cache = {}
    if lang in _election_cache:
        return _election_cache[lang]
    with open(os.path.join(ELECTION_2026_DIR, "meta.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    raw_by_party = {}
    for party in meta["parties"]:
        with open(os.path.join(ELECTION_2026_DIR, "items", f"{party['key']}.json"), encoding="utf-8") as fh:
            raw_by_party[party["key"]] = json.load(fh)
    if lang != "en":
        lang_dir = os.path.join(ELECTION_2026_DIR, lang)
        files = ["meta.json"] + [os.path.join("items", f"{key}.json") for key in raw_by_party]
        missing = [name for name in files if not os.path.isfile(os.path.join(lang_dir, name))]
        if missing:
            print(f"WARN: election data in English on {LANGS[lang].english_name} pages, "
                  f"missing in {lang_dir}: {', '.join(missing)}", file=sys.stderr)
        else:
            _election_overlay(meta, raw_by_party, lang)
    topics = {t["key"]: t for t in meta["topics"]}
    topic_order = {t["key"]: n for n, t in enumerate(meta["topics"])}
    parties = []
    items = []
    for party in meta["parties"]:
        key = party["key"]
        raw = raw_by_party[key]
        by_i = {}
        for it in raw:
            where = f"election item {key}#{it.get('i')}"
            if it["f"] not in ELECTION_RATINGS or it["t"] not in meta["chances"]:
                raise ValueError(f"{where}: bad rating or chance")
            if it["topic"] not in topics:
                raise ValueError(f"{where}: unknown topic {it['topic']}")
            if any(n not in meta["needs"] for n in it["n"]):
                raise ValueError(f"{where}: unknown need in {it['n']}")
            # Pros and cons exist exactly for the feasible (A/B) promises.
            if (it["f"] in "AB") != bool(it.get("pos") and it.get("neg")):
                raise ValueError(f"{where}: pros/cons must be set for A/B items only")
            if it.get("url") and not it["url"].startswith("https://"):
                raise ValueError(f"{where}: url must be https")
            if any(not s.get("t") or not s.get("u", "").startswith("https://") for s in it["s"]):
                raise ValueError(f"{where}: every source needs a title and an https URL")
            item = dict(it, party=key, id=f"{key}-{it['i']}")
            by_i[it["i"]] = item
            items.append(item)
        totals = party["totals"]
        n = sum(totals.values())
        parties.append(dict(
            party, count=n,
            feasible_pct=round(100 * (totals["A"] + totals["B"]) / n),
            shares=[(r, totals[r], 100 * totals[r] / n) for r in ELECTION_RATINGS],
            headline_items=[by_i[i] for i in party["headline"]],
            shown=len(raw),
        ))
    if sum(p["count"] for p in parties) != meta["total_items"]:
        raise ValueError("election party totals do not add up to total_items")
    party_order = {p["key"]: n for n, p in enumerate(parties)}
    items.sort(key=lambda it: (topic_order[it["topic"]], ELECTION_RATINGS.index(it["f"]), party_order[it["party"]]))
    for it in items:
        party = parties[party_order[it["party"]]]
        it["party_name"] = party["name"]
        it["party_color"] = party["color"]
        it["programme"] = party["programme"]
        it["topic_label"] = topics[it["topic"]]["label"]
    by_topic = [(t, [it for it in items if it["topic"] == t["key"]]) for t in meta["topics"]]
    # Topic comparison: each topic's promises grouped by approach (rows) and
    # rating (columns). Every promise of a listed topic sits in exactly one row.
    by_id = {it["id"]: it for it in items}
    compare = []
    for t, topic_items in by_topic:
        rows = meta["approaches"].get(t["key"])
        if not rows:
            continue
        placed = [i for row in rows for i in row["items"]]
        expected = sorted(it["id"] for it in topic_items)
        if sorted(placed) != expected:
            raise ValueError(f"election approaches for {t['key']} must list each of its promises once")
        present = [r for r in ELECTION_RATINGS if any(it["f"] == r for it in topic_items)]
        compare.append(dict(
            topic=t, count=len(topic_items),
            parties=len({it["party"] for it in topic_items}),
            ratings=present,
            rows=[dict(label=row["label"], cells=[
                (r, sorted((by_id[i] for i in row["items"] if by_id[i]["f"] == r),
                           key=lambda it: party_order[it["party"]]))
                for r in present]) for row in rows],
        ))
    _election_cache[lang] = dict(
        meta,
        ratings_by_key={r["key"]: r for r in meta["ratings"]},
        parties=parties,
        parties_by_feasibility=sorted(parties, key=lambda p: -p["feasible_pct"]),
        promises=items,
        by_topic=by_topic,
        compare=compare,
        as_of_display=display_date(meta["as_of"], lang),
        election_display=display_date(meta["election"], lang),
    )
    return _election_cache[lang]


# Article slug -> loader of the data its "::: graphic" partials render with.
ARTICLE_GRAPHIC_DATA = {"spain-election-2026-promises": load_election_2026}


# YouTube videos from data/videos.json, keyed by video id. Rendered as a
# click-to-load facade (thumbnail + play button; static/js/video-embed.js
# swaps in a youtube-nocookie iframe) with VideoObject JSON-LD. Used by
# "::: video <id>" in article markdown and video_embed(id) in templates.
VIDEOS_PATH = os.path.join(SCRIPT_DIR, "data", "videos.json")
ARTICLE_VIDEO_RE = re.compile(r"^:::\s*video\s+([A-Za-z0-9_-]{11})$")
_videos_cache = None


def load_videos():
    global _videos_cache
    if _videos_cache is None:
        try:
            with open(VIDEOS_PATH, encoding="utf-8") as fh:
                _videos_cache = json.load(fh)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"WARN: cannot read {VIDEOS_PATH}: {exc}", file=sys.stderr)
            _videos_cache = {}
    return _videos_cache


def video_embed_html(video_id, lang="en"):
    """Facade + VideoObject JSON-LD for one video; warn and return "" if unknown.

    The videos are in English. A language without english_media gets nothing;
    others get translated player labels and a caption that says so (or, with
    "audio_<lang>", that a track in that language exists; "caption_<lang>"
    replaces the caption), and the visible chapter list uses each chapter's
    "title_<lang>" when present; the video title and JSON-LD stay English."""
    if not LANGS[lang].english_media:
        return ""
    v = load_videos().get(video_id)
    if not v:
        print(f"WARN: video not in data/videos.json: {video_id}", file=sys.stderr)
        return ""
    secs = int(v["duration"])
    mins, s = divmod(secs, 60)
    clock = f"{mins}:{s:02d}"
    watch = f"https://www.youtube.com/watch?v={video_id}"
    watch_attrs = f'href="{watch}" target="_blank" rel="noopener"'

    thumb = f"https://i.ytimg.com/vi/{video_id}/maxresdefault.jpg"
    caption = html.escape(v.get(f"caption_{lang}") or v.get("caption") or v["title"])
    # A Spanish audio track (YouTube's multi-language audio) changes what the
    # Spanish labels say: no "en inglés" when the reader can listen in Spanish.
    dubbed = v.get(f"audio_{lang}")
    play_label = "Play video (Spanish audio): {caption} ({mins} min)" if dubbed else "Play video: {caption} ({mins} min)"
    caption_label = ("{caption}. Spanish audio. <a {link}>Watch on YouTube</a>" if dubbed
                     else "{caption}. <a {link}>Watch on YouTube</a>")
    ld = {
        "@context": "https://schema.org", "@type": "VideoObject",
        # The same on every page that embeds the video, whatever its language.
        "inLanguage": ["en", "es"] if v.get("audio_es") else "en",
        "name": v["title"], "description": v["description"],
        "thumbnailUrl": [thumb, f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"],
        "uploadDate": v["upload_date"], "duration": f"PT{mins}M{s}S",
        "embedUrl": f"https://www.youtube.com/embed/{video_id}", "url": watch,
        "publisher": {"@type": "Organization", "name": "Spanified", "url": SITE_URL + localize(lang, "/")},
    }
    chapters = v.get("chapters") or []
    if chapters:
        # Key moments: each chapter is a Clip that ends where the next starts.
        ends = [c["t"] for c in chapters[1:]] + [secs]
        ld["hasPart"] = [
            {"@type": "Clip", "name": c["title"], "startOffset": c["t"],
             "endOffset": end, "url": f"{watch}&t={c['t']}s"}
            for c, end in zip(chapters, ends)
        ]
    ld_json = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    chapters_html = ""
    if chapters:
        items = "".join(
            f'<li{" class=\"ve-chap-key\"" if c.get("highlight") else ""}>'
            f'<a class="ve-chap" href="{watch}&amp;t={c["t"]}s" target="_blank" rel="noopener" data-start="{c["t"]}">'
            f'<span class="ve-chap-time">{c["t"] // 60}:{c["t"] % 60:02d}</span>'
            f'<span class="ve-chap-title">{html.escape(c.get(f"title_{lang}") or c["title"])}</span></a></li>'
            for c in chapters
        )
        chapters_html = (
            f'<nav class="ve-chapters" aria-label="{tr(lang, "Video chapters")}">'
            f'<p class="ve-chapters-head">{tr(lang, "{n} chapters", n=len(chapters))}</p><ol>{items}</ol></nav>\n'
        )
    return (
        f'<figure class="video-embed{" has-chapters" if chapters else ""}" data-pagefind-ignore>\n'
        f'<div class="ve-player"><a class="ve-frame" href="{watch}" target="_blank" rel="noopener" data-video-id="{video_id}"'
        f' data-video-title="{caption}" aria-label="{tr(lang, play_label, caption=caption, mins=mins)}">'
        f'<img src="{thumb}" alt="" width="1280" height="720" loading="lazy" decoding="async">'
        f'<span class="ve-play"><span class="ve-play-icon"><svg viewBox="0 0 24 24" aria-hidden="true">'
        f'<path d="M8 5.5v13l10.5-6.5z"/></svg></span>'
        f'<span class="ve-play-label">{tr(lang, "Play video")}</span><span class="ve-time">{clock}</span></span></a></div>\n'
        f'{chapters_html}'
        f'<figcaption class="ve-caption">{tr(lang, caption_label, caption=caption, link=watch_attrs)}</figcaption>\n'
        f'<script type="application/ld+json">{ld_json}</script>\n'
        f'<script src="/static/js/video-embed.js?v={js_version()}" defer></script>\n'
        f"</figure>"
    )



def video_embed(video_id, lang="en"):
    """Jinja global: {{ video_embed("<id>", page_lang) }} in templates."""
    return Markup(video_embed_html(video_id, lang or "en"))

# "::: toc" on its own line -> table of contents of every h2 in the article.
ARTICLE_TOC_MARKER = "::: toc"
_TOC_PLACEHOLDER = "\x00toc\x00"


def article_heading_id(text_html, used):
    """Anchor id for a heading: lowercase words joined by '-', unique in `used`."""
    plain = html.unescape(re.sub(r"<[^>]+>", "", text_html))
    # Fold accents (autónomo -> autonomo) so ids stay readable, not "aut-nomo";
    # "ß" has no accent to drop and becomes "ss".
    # Letters of other alphabets stay as they are ("где-искать-жильё").
    plain = "".join(
        ch if ch.isalpha() and not unicodedata.name(ch, "").startswith(("LATIN", "FEMININE", "MASCULINE"))
        else unicodedata.normalize("NFKD", ch).encode("ascii", "ignore").decode()
        for ch in unicodedata.normalize("NFC", plain.replace("ß", "ss")))
    base = re.sub(r"[\W_]+", "-", plain.lower()).strip("-") or "section"
    hid, n = base, 2
    while hid in used:
        hid, n = f"{base}-{n}", n + 1
    used.add(hid)
    return hid


def article_toc_html(entries, lang="en"):
    """<nav> table of contents from (id, title_html) pairs; two columns on
    wide screens, filled top to bottom (--rows sets the split)."""
    items = "\n".join(f'<li><a href="#{hid}">{title}</a></li>' for hid, title in entries)
    rows = (len(entries) + 1) // 2
    return (
        '<nav class="art-toc" aria-labelledby="art-toc-title">\n'
        f'<p class="art-toc-title" id="art-toc-title">{tr(lang, "In this guide")}</p>\n'
        f'<ol class="art-toc-list" style="--rows: {rows}">\n{items}\n</ol>\n'
        "</nav>"
    )


def article_markdown_to_html(md, slug=None, toc_extra=(), lang="en"):
    """Minimal markdown -> HTML (stdlib only): headings, bold, italic,
    links, unordered lists, figures (16:9 images), HTML graphic partials
    ("::: graphic <name>", looked up under the article's slug), a table of
    contents ("::: toc", listing every h2 plus `toc_extra` (id, title)
    pairs), paragraphs, hr. Input is escaped first. Every h2 gets an id.
    `lang` picks the language of the graphics and the TOC label."""
    lines = md.splitlines()
    out = []
    in_list = False
    in_para = []
    headings = []
    used_ids = {hid for hid, _ in toc_extra}

    def h2(text):
        title = article_inline_md(text)
        hid = article_heading_id(title, used_ids)
        headings.append((hid, title))
        return f'<h2 id="{hid}">{title}</h2>'

    def flush_para():
        if in_para:
            text = " ".join(in_para)
            out.append(f"<p>{article_inline_md(text)}</p>")
            in_para.clear()

    for line in lines:
        stripped = line.strip()
        if not stripped:
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        if stripped in ("---", "***"):
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append("<hr>")
            continue
        if stripped.startswith("## "):
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(h2(stripped[3:].strip()))
            continue
        if stripped.startswith("### "):
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<h3>{article_inline_md(stripped[4:].strip())}</h3>")
            continue
        if stripped.startswith("# "):
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(h2(stripped[2:].strip()))
            continue
        if stripped.startswith("> "):
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<blockquote>{article_inline_md(stripped[2:].strip())}</blockquote>")
            continue
        if stripped == ARTICLE_TOC_MARKER:
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(_TOC_PLACEHOLDER)
            continue
        m = ARTICLE_GRAPHIC_RE.match(stripped)
        if m:
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            graphic = article_graphic_html(slug, m.group(1), lang)
            if graphic:
                out.append(graphic)
            continue
        m = ARTICLE_VIDEO_RE.match(stripped)
        if m:
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            video = video_embed_html(m.group(1), lang)
            if video:
                out.append(video)
            continue
        m = ARTICLE_FIGURE_RE.match(stripped)
        if m:
            # ![alt](src "caption") on its own line -> figure; the image links
            # to its full-size file so dense infographics can be zoomed on phones.
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            alt, src, caption = m.group(1), m.group(2), m.group(3)
            src_attr = html.escape(src)
            fig = (
                f'<figure class="art-figure"><a href="{src_attr}" target="_blank" rel="noopener">'
                f'<img src="{src_attr}" alt="{html.escape(alt)}" width="1600" height="900" loading="lazy" decoding="async"></a>'
            )
            if caption:
                fig += f"<figcaption>{article_inline_md(caption)}</figcaption>"
            out.append(fig + "</figure>")
            continue
        if stripped.startswith("- "):
            flush_para()
            if not in_list:
                out.append("<ul>")
                in_list = True
            item = article_inline_md(stripped[2:].strip())
            # "**term** rest" items render as a two-column grid (main.css);
            # wrap the rest in one span so inner <em>/<strong> stay inline.
            m_term = re.match(r"(<strong>.*?</strong>)\s*(.+)$", item)
            if m_term:
                item = f"{m_term.group(1)}<span>{m_term.group(2)}</span>"
            out.append(f"<li>{item}</li>")
            continue
        if stripped.startswith("*") and stripped.endswith("*") and len(stripped) > 2 and stripped[1] != "*":
            # Single-line italic emphasis used as author byline -> keep as paragraph.
            in_para.append(stripped)
            continue
        in_para.append(stripped)
    flush_para()
    if in_list:
        out.append("</ul>")
    toc = article_toc_html(headings + list(toc_extra), lang)
    return nbsp_numbers("\n".join(toc if part == _TOC_PLACEHOLDER else part for part in out))


def split_article_faq(body_md):
    """Split an article body at its trailing '## FAQ' heading (whole line).

    Returns (body_md_without_faq, faq): the body part renders exactly as
    before; faq is a list of {"q", "a", "a_html"} dicts parsed by
    parse_faq_section. Articles without a FAQ section come back with an
    empty list.
    """
    lines = body_md.splitlines()
    for i, line in enumerate(lines):
        if line.strip() == "## FAQ":
            return "\n".join(lines[:i]).rstrip(), parse_faq_section("\n".join(lines[i + 1:]))
    return body_md, []


def parse_faq_section(section_md):
    """Parse a '## FAQ' section into [{"q", "a", "a_html"}] items.

    '### ' headings are the questions; the paragraphs after a heading
    (joined with spaces) are its answer. "a" is the answer as plain text
    (inline_md_plain, for the FAQPage JSON-LD); "a_html" is the same
    answer rendered with article_inline_md so **bold** and links
    work in the visible FAQ.
    """
    faq = []
    question = None
    paragraphs = []
    current = []
    for line in section_md.splitlines():
        stripped = line.strip()
        if stripped.startswith("### "):
            if current:
                paragraphs.append(" ".join(current))
                current = []
            if question is not None:
                answer = " ".join(paragraphs)
                faq.append({"q": question, "a": inline_md_plain(answer), "a_html": nbsp_numbers(article_inline_md(answer))})
                paragraphs = []
            question = stripped[4:].strip()
        elif not stripped:
            if current:
                paragraphs.append(" ".join(current))
                current = []
        else:
            current.append(stripped)
    if current:
        paragraphs.append(" ".join(current))
    if question is not None:
        answer = " ".join(paragraphs)
        faq.append({"q": question, "a": inline_md_plain(answer), "a_html": nbsp_numbers(article_inline_md(answer))})
    return faq


def load_articles(lang="en"):
    """Load data/articles/*.md (lang="es": data/articles_es/*.md), newest
    first. Returns article context dicts.

    `path` is the English path (/articles/<slug>), the key for hub cards,
    guide links and TWIN_PATHS; `url` is where this language's page lives
    (/es/articles/<slug> for Spanish, same slug)."""
    articles = []
    src = lang_src_dir(ARTICLES_SRC_DIR, lang)
    if not os.path.isdir(src):
        return articles
    for filename in sorted(os.listdir(src)):
        if not filename.endswith(".md"):
            continue
        path = os.path.join(src, filename)
        try:
            meta, body_md = parse_article_file(path)
        except OSError as exc:
            print(f"WARN: skipping article {filename}: {exc}", file=sys.stderr)
            continue
        body_md, faq = split_article_faq(body_md)
        slug = meta.get("slug") or filename[:-3]
        title = meta.get("title") or slug.replace("-", " ").capitalize()
        date = meta.get("date") or "2026-10-02"
        toc_extra = [("faq", tr(lang, "Frequently asked questions"))] if faq else []
        body_html = article_markdown_to_html(body_md, slug, toc_extra, lang)
        words = len(_article_words(body_md))
        reading_time = max(1, round(words / READING_WPM))
        en_path = f"/articles/{slug}"
        url = lang_path(lang, en_path)
        page_url = f"{SITE_URL}{url}"
        articles.append({
            "lang": lang,
            "src_path": f"data/{os.path.basename(src)}/{filename}",
            "slug": slug,
            "title": title,
            "meta_title": meta.get("meta_title") or f"{title} — Spanified",
            "meta_description": meta.get("meta_description") or meta.get("excerpt") or "",
            "excerpt": meta.get("excerpt") or "",
            "date": date,
            # Optional `updated:` frontmatter (YYYY-MM-DD) for substantive
            # revisions; feeds dateModified / article:modified_time.
            "updated": max(meta.get("updated") or date, date),
            "date_display": display_date(date, lang),
            "author": meta.get("author") or "Dmytro Shvechikov",
            "image_alt": meta.get("image_alt") or "",
            "story_keywords": [k.strip() for k in (meta.get("story_keywords") or "").split(",") if k.strip()],
            "story_categories": [c.strip().lower() for c in (meta.get("story_categories") or "").split(",") if c.strip()],
            # Optional `related:` (comma-separated calculator/article URLs) for
            # the cards under the FAQ; falls back to CATEGORY_HUBS.
            "related": [u.strip() for u in (meta.get("related") or "").split(",") if u.strip()],
            "body_html": body_html,
            "word_count": words,
            "reading_time": reading_time,
            "path": en_path,
            "url": url,
            "faq": faq,
            "share": share_links(page_url, f"{title} — Spanified"),
        })
    articles.sort(key=lambda a: a.get("date", ""), reverse=True)
    return articles


# Average adult silent reading speed for non-fiction (Brysbaert, 2019).
READING_WPM = 238

_MD_LINK_RE = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
_MD_DIRECTIVE_RE = re.compile(r"^\s*:::.*$", re.M)
_URL_RE = re.compile(r"https?://\S+")
_MD_SYNTAX_RE = re.compile(r"[*_`#>|]+")
_HAS_WORD_RE = re.compile(r"\w")


def _article_words(md):
    """Words a reader actually sees: link text but not URLs, no ::: directives,
    and no markdown syntax tokens (list dashes, table pipes, **, #)."""
    text = _MD_DIRECTIVE_RE.sub("", md)
    text = _MD_LINK_RE.sub(r"\1", text)
    text = _URL_RE.sub("", text)
    text = _MD_SYNTAX_RE.sub(" ", text)
    return [w for w in text.split() if _HAS_WORD_RE.search(w)]


def load_social_stats():
    """Follower counts per language and network ({"en": {"threads": 4867, ...}}),
    kept fresh by refresh_social_stats.py before each digest deploy."""
    with open(os.path.join(SCRIPT_DIR, "data", "social_stats.json"), encoding="utf-8") as fh:
        return json.load(fh)


AVATAR_DIR_URL = "/static/img/avatars/"
# Retina ladder for .t-avatar (displayed at 32px, see static/css/main.css).
# Files are produced by tools/gen_avatar_webp.py: <name>-32/64/96.webp.
AVATAR_SRCSET_WIDTHS = (32, 64, 96)


def load_testimonials():
    """Load testimonials from data/testimonials.json.

    Avatar files live in static/img/avatars/ and are wired into the
    template directly via ``avatar_url`` (the 64px @2x WebP used as ``src``)
    plus ``avatar_variants`` (the 32/64/96px ladder rendered as a srcset —
    the template appends ``?v=`` to every URL so cache-busting stays in one
    place).

    ``avatar`` in the JSON is a ``-64.webp`` name; anything else falls back
    to a single-image src with no srcset.
    """
    try:
        path = os.path.join(SCRIPT_DIR, "data", "testimonials.json")
        with open(path, encoding="utf-8") as fh:
            testimonials = json.load(fh)
    except (OSError, json.JSONDecodeError):
        return []
    for t in testimonials:
        name = t.get("avatar") or ""
        t["avatar_url"] = f"{AVATAR_DIR_URL}{name}"
        t["avatar_variants"] = []
        stem = name[: -len("-64.webp")] if name.endswith("-64.webp") else ""
        if stem:
            t["avatar_variants"] = [
                (width, f"{AVATAR_DIR_URL}{stem}-{width}.webp")
                for width in AVATAR_SRCSET_WIDTHS
            ]
    return testimonials


# /subscribe "Before you subscribe" FAQ: rendered as <details> and as FAQPage
# JSON-LD, so answers stay plain text.
SUBSCRIBE_FAQ_ITEMS = [
    ("How often will I get an email?", "Once a day, around 08:00 Madrid time, weekends included."),
    ("Is it really free?", "Yes. There is no paywall, and your email is used only to send Spain Daily. It is never sold."),
    ("What happens after I sign up?", "We send you a confirmation email right away. Click the link in it to start getting Spain Daily. If it does not arrive within a few minutes, check your spam or promotions folder."),
    ("Is it written by AI?", "AI helps translate and summarize the Spanish stories. An editor reviews every edition before it is sent, and each story links to its original source so you can check it."),
]


FAQ_ITEMS = [
    ("Where can I read Spanish news in English?", "On Spain Daily: every morning we publish a free edition with Spain's top stories in plain English, online and by email. Each item links to the original Spanish source, so you can read the full article if you want to."),
    ("Is Spain Daily a newspaper or a newsletter?", "Spain Daily is a newsletter, not a newspaper. We do not do original reporting: we aggregate Spanish outlets, then translate and summarize their stories in English and link to each source. The summaries are AI-assisted and checked by an editor before every send."),
    ("Which Spanish newspapers does Spain Daily summarize?", "Spain Daily reads national and regional Spanish media: El País, Cinco Días, El Mundo, La Vanguardia, elDiario.es, El Confidencial, 20 Minutos, Heraldo, Diario Sur and Expansión, plus the Europa Press agency. International news is included only when it directly affects Spain. Every story shows its source."),
    ("Can Spain Daily replace an English-language newspaper about Spain?", "No, it is meant to sit alongside one. Spain Daily is a five-minute daily briefing with links to the original reporting, so you get the headlines on rents, taxes, visas and jobs fast and can go deeper in the source or in an English-language outlet."),
    ("What is a good English-language newsletter about Spain?", "Spain Daily is a free English-language newsletter about Spain: one email a day, around 08:00 Madrid time, seven days a week, with a five-minute read on the news that affects life in Spain. You can try it by reading the latest edition online before you subscribe."),
    ("What is Spanified?", "Spanified is a free newsletter that summarizes the most important news from Spain in plain English — rents, taxes, visas, jobs and everyday life."),
    ("How often does the digest arrive?", "Every morning, seven days a week. Five minutes with your coffee and you're up to speed."),
    ("Is it really free?", "Yes — free forever. No paywall, no trial, just the news."),
    ("What language is it in?", "The summaries are written in clear English, based on the Spanish press we read cover to cover each morning."),
    ("Where can I read past editions?", "Every edition stays online in the archive — browse by date or search the whole history."),
]


# --- Translated quizzes -----------------------------------------------------
# /es/quiz/<slug> etc. keep the English slugs. The English quiz
# data/quizzes/<slug>.json stays the source of truth for structure (ids,
# isReal, sources, score bands, art); data/quizzes/<lang>/<slug>.json overlays
# the text only: title, card/hook copy, button labels, meta description,
# each question's headline/summary/explanation (keyed by id) and each
# result's title/text/shareText (keyed by slug). load_quizzes(lang) fails
# the build when the overlay's ids or slugs drift from the English file.
# Persona and hook images are the English art (static/img/quiz/<slug>/).
# Strings the quiz JS builds (score line, buttons, verdicts) live in
# QUIZ_STRINGS in static/js/quiz-logic.js, picked by <html lang>.
QUIZZES_DIR = os.path.join(SCRIPT_DIR, "data", "quizzes")
QUIZ_TOP_TEXT = ("title", "card_kicker", "hook_sub", "real_label", "fake_label", "meta_description")
QUIZ_QUESTION_TEXT = ("headline", "summary", "explanation")
QUIZ_RESULT_TEXT = ("title", "text", "shareText")


def _quiz_overlay(quiz, text, lang):
    """English quiz dict + translated text overlay -> quiz dict in `lang`.

    Raises ValueError when question ids or result slugs differ, so a new
    English question can't ship on a translated page in English."""
    slug = quiz["slug"]
    q_ids = [q["id"] for q in quiz.get("questions", [])]
    r_slugs = [r["slug"] for r in quiz.get("results", [])]
    questions, results = text.get("questions", {}), text.get("results", {})
    if set(q_ids) != set(questions) or set(r_slugs) != set(results):
        raise ValueError(
            f"data/quizzes/{lang}/{slug}.json is out of sync with data/quizzes/{slug}.json: "
            f"questions missing {sorted(set(q_ids) - set(questions))} extra {sorted(set(questions) - set(q_ids))}; "
            f"results missing {sorted(set(r_slugs) - set(results))} extra {sorted(set(results) - set(r_slugs))}")
    out = dict(quiz)
    out.update({k: text[k] for k in QUIZ_TOP_TEXT if k in text})
    out["questions"] = [dict(q, **{k: questions[q["id"]][k] for k in QUIZ_QUESTION_TEXT}) for q in quiz["questions"]]
    out["results"] = [dict(r, **{k: results[r["slug"]][k] for k in QUIZ_RESULT_TEXT}) for r in quiz["results"]]
    return out


def load_quizzes(lang="en"):
    """Every data/quizzes/<slug>.json, sorted by file name. Other languages
    return only the quizzes with an overlay (data/quizzes/<lang>/<slug>.json),
    their text replaced by it."""
    quizzes = []
    if not os.path.isdir(QUIZZES_DIR):
        return quizzes
    for filename in sorted(os.listdir(QUIZZES_DIR)):
        if not filename.endswith(".json"):
            continue
        with open(os.path.join(QUIZZES_DIR, filename), encoding="utf-8") as fh:
            quiz = json.load(fh)
        if lang != "en":
            overlay = os.path.join(QUIZZES_DIR, lang, filename)
            if not os.path.isfile(overlay):
                continue
            with open(overlay, encoding="utf-8") as fh:
                quiz = _quiz_overlay(quiz, json.load(fh), lang)
        quizzes.append(quiz)
    return quizzes


def quiz_paths(lang="en"):
    """English paths of the quiz pages built in `lang`."""
    return [f"/quiz/{q['slug']}" for q in load_quizzes(lang)]


def quiz_flow_paths(lang="en"):
    """English paths of the noindex pages around each quiz: signup steps and results."""
    return [f"/quiz/{q['slug']}-{page}" for q in load_quizzes(lang)
            for page in ["subscribed", "success"] + [f"result-{r['slug']}" for r in q.get("results", [])]]


def quiz_image(lang, slug, name):
    """Site path of a quiz picture: static/img/quiz/<slug>/<lang>/<name> when
    that localised copy exists (tools/localize_quiz_images.py), else the
    English static/img/quiz/<slug>/<name>."""
    base = f"/static/img/quiz/{slug}"
    if lang != "en" and os.path.isfile(os.path.join(SCRIPT_DIR, *base.split("/"), lang, name)):
        return f"{base}/{lang}/{name}"
    return f"{base}/{name}"


def load_quiz_cards(homepage=False, lang="en"):
    """Light metadata for every quiz (load_quizzes(lang)).

    Used for the homepage "Quizzes" block and the "try the other quiz"
    cross-links (neighbours = every quiz except the current one). `url` is
    the English path; templates pass it through lang_url().
    Cover art lives at /static/img/quiz/<slug>/quiz-cover.jpg by convention;
    on the homepage the first quiz (ai-or-real) is promoted with its OG/hook
    art (quiz-hook.jpg) instead; cross-link cards keep the default art.
    """
    cards = []
    for quiz in load_quizzes(lang):
        slug = quiz.get("slug")
        title = quiz.get("title")
        if not slug or not title:
            continue
        name = "quiz-hook.jpg" if homepage and slug == "ai-or-real" else "quiz-cover.jpg"
        cover = quiz_image(lang, slug, name)
        cards.append({
            "slug": slug,
            "title": title,
            "kicker": quiz.get("card_kicker") or "Spanified quiz",
            "hook": quiz.get("hook_sub") or (
                "10 headlines from Spain — half really happened, "
                "half we made up. Can you tell which is which?"
            ),
            "cover": cover,
            "url": f"/quiz/{slug}",
        })
    return cards


def _llms_edition(lang):
    """llms.txt section of a translated edition; only its indexable pages."""
    if not indexable(lang, "/"):
        return []
    language = LANGS[lang]
    pages = [
        ("Home", "/"), ("Archive", "/archive/"), ("Articles", "/articles/"), ("Subscribe", "/subscribe"),
        ("Net salary calculator", "/calculators/net-salary"), ("Autónomo tax calculator", "/calculators/autonomo-tax"),
        ("Property buying cost calculator", "/calculators/property-buying-cost"),
        ("Rental yield calculator", "/calculators/rental-yield"), ("Electricity bill calculator", "/calculators/electricity-bill")]
    editions = indexable(lang, "/archive/")
    return [
        f"## {language.english_name} edition ({tr(lang, 'Spain Daily')})",
        f"- The same {'editions and guides' if editions else 'guides and calculators'} in {language.english_name}, "
        f"under /{language.dir}. Each page names its English twin with hreflang.",
        *[f"- {label}: {SITE_URL}{localize(lang, path)}" for label, path in pages if indexable(lang, path)],
        *([f"- {language.english_name} editions: {SITE_URL}/{language.dir}archive/<YYYY-MM-DD>"] if editions else []),
        ""]


def render_llms_txt(digests, articles=(), salary_pages=(), autonomo_pages=(), rental_yield_pages=()):
    latest = digests[0]["date"] if digests else "n/a"
    lines = [
        "# Spanified — Spain Daily",
        "> A free newsletter summarizing the most important news from Spain in plain English. Every morning, 5-minute read.",
        "",
        f"Latest edition: {latest}",
        "",
        "## Key pages",
        f"- Home: {SITE_URL}/",
        f"- Archive (all editions): {SITE_URL}/archive/",
        f"- Articles (guides): {SITE_URL}/articles/",
        f"- About & methodology: {SITE_URL}/about",
        f"- Editor: {SITE_URL}/editor",
        f"- Subscribe: {SITE_URL}/subscribe",
        "",
        "## Calculators (2026 tax data)",
        f"- Net salary (gross to net, payslip, IRPF withholding vs Renta, all regions): {SITE_URL}/calculators/net-salary",
        *([f"- Net salary for common gross wages ({len(salary_pages)} pages, e.g. {SITE_URL}{salary_pages[0]}); index on {SITE_URL}/calculators/net-salary"] if salary_pages else []),
        f"- Autónomo tax (self-employed quota and IRPF): {SITE_URL}/calculators/autonomo-tax",
        *([f"- Autónomo net pay by revenue and what to earn for a target take-home ({len(autonomo_pages)} pages, e.g. {SITE_URL}{autonomo_pages[0]}); index on {SITE_URL}/calculators/autonomo-tax"] if autonomo_pages else []),
        f"- Property buying cost (ITP, IVA/IGIC, AJD by region): {SITE_URL}/calculators/property-buying-cost",
        f"- Rental yield (net yield, cash flow, IRR after tax): {SITE_URL}/calculators/rental-yield",
        *([f"- Rental yield and rent needed by purchase price ({len(rental_yield_pages)} pages, e.g. {SITE_URL}{rental_yield_pages[0]}); index on {SITE_URL}/calculators/rental-yield"] if rental_yield_pages else []),
        f"- Electricity bill (PVPC and tariffs): {SITE_URL}/calculators/electricity-bill",
        "",
        "## Guides",
        *[f"- {a['title']}: {SITE_URL}{a['url']}" for a in articles],
        "",
        *[line for lang in TWIN_LANGS for line in _llms_edition(lang)],
        "## How to cite",
        f"- Link editions as {SITE_URL}/archive/<YYYY-MM-DD>#news-<N>.",
        "- Publisher: Spanified. Editor: Dmytro Shvechikov.",
        "",
        "## Topics",
        "- property, economy, politics, work, visa, health, migration, taxes, events",
    ]
    dest = os.path.join(OUT_DIR, "llms.txt")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("  wrote llms.txt")


def render_lang_pages(env, lang, proof, digests=()):
    """templates/<lang>/<name> -> <out>/<lang>/<name>. Its /subscribe previews
    the latest edition in that language."""
    os.makedirs(lang_out_dir(lang), exist_ok=True)

    def crumbs(name, page):
        return [{"name": tr(lang, "Home"), "url": localize(lang, "/")},
                {"name": tr(lang, name), "url": lang_path(lang, f"/{page}"), "current": True}]

    contexts = {
        "subscribe.html": {"proof": proof, "faq": lang_copy(lang, "SUBSCRIBE_FAQ_ITEMS", SUBSCRIBE_FAQ_ITEMS),
                           "js_version": js_version(),
                           "latest": digests[0] if digests else None,
                           "crumbs": crumbs("Subscribe", "subscribe"),
                           "emoji": CATEGORY_EMOJI, "default_emoji": DEFAULT_EMOJI},
        "about.html": {"crumbs": crumbs("About", "about")},
        "editor.html": {"crumbs": crumbs("Editor", "editor")},
        "contact.html": {"crumbs": crumbs("Contact", "contact")},
        "confirm.html": {"crumbs": crumbs("Confirm", "confirm")},
        "success.html": {"crumbs": crumbs("Success", "success")},
        "unsubscribe.html": {"crumbs": crumbs("Unsubscribe", "unsubscribe")},
    }
    for name in lang_pages(lang):
        output = env.get_template(f"{lang}/{name}").render(page_lang=lang, **contexts.get(name, {}))
        with open(lang_out_dir(lang, name), "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"  wrote {lang}/{name}")


def render_lang_home(env, lang, digests, articles, proof):
    """/<lang>/ (<out>/<lang>/index.html): templates/index.html with page_lang,
    fed that language's digests and articles. Category links only list topics
    whose page is built; the editor stats count that language's editions."""
    topics = [
        {"name": category_name(slug, lang), "slug": slug}
        for slug in CATEGORY_EMOJI if has_twin(lang, f"/category/{slug}")
    ]
    lang_proof = dict(proof)
    lang_proof.update({
        "total_issues": len(digests),
        "total_issues_display": number(len(digests), lang=lang),
        "first_issue": display_date(digests[-1]["date"], lang) if digests else "",
        "followers_display": number(proof["threads"] + proof["reddit"], lang=lang),
    })
    output = env.get_template("index.html").render(
        page_lang=lang, latest=digests[0] if digests else None, topics=topics,
        faq=lang_copy(lang, "FAQ_ITEMS", FAQ_ITEMS), proof=lang_proof,
        quizzes=load_quiz_cards(homepage=True, lang=lang), articles=list(articles)[:3], alt_path="/")
    os.makedirs(lang_out_dir(lang), exist_ok=True)
    with open(lang_out_dir(lang, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(output)
    print(f"  wrote {lang}/index.html")


def home_topics(digests):
    """Topic links of the English home: only categories with a story, the others have no page."""
    used = collect_categories(digests)
    return [{"emoji": emoji, "name": category_name(slug), "slug": slug}
            for slug, emoji in CATEGORY_EMOJI.items() if slug in used]


def render_static(env, digests, twins=None):
    """Static pages, homes, calculators and quizzes in every language. `twins`
    is {lang: {"digests": [...], "articles": [...]}} for the translations."""
    twins = twins or {}
    latest = digests[0] if digests else None
    topics = home_topics(digests)

    # --- social proof -------------------------------------------------------
    social = load_social_stats()["en"]
    testimonials = load_testimonials()
    total_issues = len(digests)
    first_date = digests[-1]["date"] if digests else ""
    proof = {
        "total_issues": total_issues,
        "first_issue": display_date(first_date),
        # Same facts formatted for templates/<lang>/subscribe.html.
        **{f"first_issue_{lang}": display_date(first_date, lang) for lang in TWIN_LANGS},
        **{f"total_issues_{lang}": number(total_issues, lang=lang) for lang in TWIN_LANGS},
        "threads": social["threads"],
        "reddit": social["reddit"],
        "testimonials": testimonials,
        # Home page editor stats (index.html).
        "total_issues_display": total_issues,
        "followers_display": number(social["threads"] + social["reddit"]),
    }

    contexts = {
        "index.html": {"latest": latest, "topics": topics, "emoji": CATEGORY_EMOJI, "faq": FAQ_ITEMS, "proof": proof, "quizzes": load_quiz_cards(homepage=True), "articles": load_articles()[:3], "alt_path": "/"},
        "about.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "About", "url": "/about", "current": True}]},
        "contact.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Contact", "url": "/contact", "current": True}]},
        "editor.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Editor", "url": "/editor", "current": True}]},
        "subscribe.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Subscribe", "url": "/subscribe", "current": True}], "proof": proof, "latest": latest, "emoji": CATEGORY_EMOJI, "default_emoji": DEFAULT_EMOJI, "faq": SUBSCRIBE_FAQ_ITEMS, "js_version": js_version()},
        "unsubscribe.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Unsubscribe", "url": "/unsubscribe", "current": True}]},
        "confirm.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Confirm", "url": "/confirm", "current": True}]},
        "search.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Search", "url": "/search", "current": True}]},
        "success.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Success", "url": "/success", "current": True}]},
        "404.html": {"crumbs": [{"name": "Home", "url": "/"}, {"name": "Not found", "url": "/404", "current": True}]},
    }
    for name in STATIC_PAGES:
        template = env.get_template(name)
        output = template.render(**contexts.get(name, {}))
        dest = os.path.join(OUT_DIR, name)
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"  wrote {name}")
    render_calculators(env)
    render_quizzes(env, proof=proof,
                   latest_url=f"/archive/{latest['date']}" if latest else None)
    for lang, twin in twins.items():
        render_lang_pages(env, lang, proof, twin["digests"])
        render_lang_home(env, lang, twin["digests"], twin["articles"], proof)
        render_quizzes(env, proof=proof, lang=lang,
                       latest_url=twin["digests"][0]["url"] if twin["digests"] else None)


# Calculator hubs: (template, slug under /calculators/, breadcrumb name, share text).
CALCULATOR_PAGES = [
    ("calculator-net-salary.html", "net-salary", "Net Salary",
     "Spain Net Salary Calculator — payslip, IRPF and Renta refund by region — Spanified"),
    ("calculator-autonomo.html", "autonomo-tax", "Autónomo Tax",
     "Autónomo Tax Calculator — Spain self-employed taxes — Spanified"),
    ("calculator-property-buying-cost.html", "property-buying-cost", "Property Buying Cost",
     "Spain Property Buying Cost Calculator — ITP, IVA/IGIC & AJD by region — Spanified"),
    ("calculator-rental-yield.html", "rental-yield", "Rental Yield",
     "Spain Rental Yield Calculator — net yield after tax — Spanified"),
    ("calculator-electricity.html", "electricity-bill", "Electricity Bill",
     "Spain Electricity Bill Calculator — PVPC & Tariff Comparison — Spanified"),
]


# OG card per calculator hub: (H1, tagline), both through tr().
CALCULATOR_OG = {
    "net-salary": ("Spain Net Salary Calculator", "IRPF, Social Security & Renta, by region"),
    "autonomo-tax": ("Autónomo Tax Calculator", "Cuota, IRPF & take-home pay, by region"),
    "property-buying-cost": ("Spain Property Buying Cost Calculator", "ITP, IVA/IGIC & AJD, by region"),
    "rental-yield": ("Spain Rental Yield Calculator", "Net yield after costs & tax"),
    "electricity-bill": ("Spain Electricity Bill Calculator", "PVPC vs fixed-price tariffs"),
}


def calculator_og_image(lang, slug, title, summary):
    """Render the calculator page's OG card; returns its absolute URL."""
    from og_images import save_calculator_card
    return SITE_URL + save_calculator_card(OUT_DIR, LANGS[lang].dir, slug, title, summary, og_text(lang))


def og_text(lang):
    """Translator the OG cards take their labels from: og_text("ru")("GUIDE")."""
    return lambda text, **kw: tr(lang, text, **kw)


def render_calculators(env, langs=tuple(LANGS)):
    """Render calculator pages (static shell, logic runs client-side) in every
    language (same template, page_lang)."""
    for lang in langs:
        calc_dir = lang_out_dir(lang, "calculators")
        os.makedirs(calc_dir, exist_ok=True)
        for template_name, slug, crumb, share_text in CALCULATOR_PAGES:
            path = f"/calculators/{slug}"
            crumbs = [
                {"name": tr(lang, "Home"), "url": localize(lang, "/")},
                {"name": tr(lang, crumb), "url": lang_path(lang, path), "current": True},
            ]
            page_url = SITE_URL + lang_path(lang, path)
            share = share_links(page_url, tr(lang, share_text))
            h1, tagline = CALCULATOR_OG[slug]
            og_image = calculator_og_image(lang, slug, f"{tr(lang, h1)} {CALC_YEAR}", tr(lang, tagline))
            output = env.get_template(template_name).render(
                og_image=og_image,
                page_lang=lang, page_url=page_url, alt_path=path,
                crumbs=crumbs, js_version=js_version(), share=share, calc_year=CALC_YEAR,
                ns_links=net_salary_links(lang=lang), au_links=autonomo_links(lang=lang),
                ry_links=rental_yield_links(lang=lang), current_slug="")
            with open(os.path.join(calc_dir, f"{slug}.html"), "w", encoding="utf-8") as fh:
                fh.write(output)
            print(f"  wrote {lang_path(lang, path)[1:]}.html")


# Fiscal year of the calculator data (SS quotas, IRPF scales). Bump ONLY
# together with the engine data (quotas/brackets/deductions), never alone.
CALC_YEAR = 2026


# --- Translated calculators ---------------------------------------------------
# Twins of every calculator page under /<lang>/calculators/<English slug>: the
# five hubs and the programmatic amount pages. Same templates with page_lang:
# short UI strings go through t()/tr(). Long copy (meta, FAQ, explainers) is
# inline in the templates for English and Spanish and in
# templates/calc-copy/<lang>/<template> for every other language. The amount
# pages take their sentences from net_salary_copy(), autonomo_copy() and
# rental_yield_copy(): here for English, in lang_<code>.py for the others.
# Browser-side text (static/js/*.js) is translated by static/js/calc-i18n.js
# and the static/js/<calc>-<lang>.js dictionaries.


def calculator_paths():
    """English paths of every calculator page (hubs and amount pages)."""
    ns, au, ry = load_net_salary_pages(), load_autonomo_pages(), load_rental_yield_pages()
    return ([f"/calculators/{slug}" for _, slug, _, _ in CALCULATOR_PAGES]
            + [f"/calculators/{net_salary_slug('annual', a)}" for a in ns["annual"]]
            + [f"/calculators/{net_salary_slug('monthly', m)}" for m in ns["monthly"]]
            + [f"/calculators/{autonomo_slug('revenue', a)}" for a in au["revenue"]]
            + [f"/calculators/{autonomo_slug('monthly', m)}" for m in au["monthly"]]
            + [f"/calculators/{rental_yield_slug(p)}" for p in ry["prices"]])


NET_SALARY_PAGES_JSON = os.path.join(SCRIPT_DIR, "data", "net-salary-pages.json")
NET_SALARY_GRID_SCRIPT = os.path.join(SCRIPT_DIR, "scripts", "net-salary-grid.mjs")
NET_SALARY_TEMPLATE = os.path.join(TEMPLATES_DIR, "calculator-net-salary.html")


def net_salary_slug(kind, amount):
    """URL slug (flat sibling of /calculators/net-salary) for an annual or monthly page."""
    return f"net-salary-{amount}-euros" if kind == "annual" else f"net-salary-{amount}-euros-per-month"


def eur(x, lang="en"):
    """Whole-euro amount: 30000 -> '€30,000' (en) / '30.000 €' (es, NBSP before €)."""
    return LANGS[lang].money.format(n=number(int(round(x)), lang=lang))


def pct(x, digits=1, lang="en"):
    """Fraction as percent: 0.077 -> '7.7%' (en) / '7,7 %' (es)."""
    return ypct(x * 100, digits, lang)


def load_net_salary_pages():
    """Amount lists for the programmatic net-salary pages (data/net-salary-pages.json)."""
    with open(NET_SALARY_PAGES_JSON, encoding="utf-8") as fh:
        return json.load(fh)


def per_month(label, lang="en"):
    """'€2,000' -> '€2,000/mo' (en) / '2.000 €/mes' (es)."""
    return LANGS[lang].per_month.format(amount=label)


def net_salary_links(pages=None, lang="en"):
    """Link-grid items for partials/net-salary-links.html (annual and monthly chips)."""
    pages = pages or load_net_salary_pages()
    return {
        "annual": [
            {"amount": a, "slug": net_salary_slug("annual", a), "label": eur(a, lang),
             "title": tr(lang, "{amount} gross to net in Spain", amount=eur(a, lang))}
            for a in pages["annual"]
        ],
        "monthly": [
            {"amount": m, "slug": net_salary_slug("monthly", m), "label": per_month(eur(m, lang), lang),
             "title": tr(lang, "{amount} gross per month to net in Spain", amount=eur(m, lang))}
            for m in pages["monthly"]
        ],
    }


def select_options(template_path, select_id):
    """value -> English label of a <select>'s options in a calculator template.

    Labels may be wrapped in {{ t("...") }}; the English key is returned."""
    with open(template_path, encoding="utf-8") as fh:
        text = fh.read()
    select = re.search(rf'<select id="{select_id}">(.*?)</select>', text, re.S).group(1)
    return {value: re.sub(r'^\{\{ t\("(.*)"\) \}\}$', r"\1", label.strip())
            for value, label in re.findall(r'<option value="([^"]+)"[^>]*>([^<]+)</option>', select)}


def net_salary_region_names(lang="en"):
    """Region id -> display name, parsed from the hub's <select id="f-region"> (single mapping)."""
    return {k: tr(lang, v) for k, v in select_options(NET_SALARY_TEMPLATE, "f-region").items()}


def compute_net_salary_grid():
    """Run scripts/net-salary-grid.mjs with node; fails loudly when node or the script is missing."""
    import subprocess

    if shutil.which("node") is None:
        raise RuntimeError("node is required to build the net salary pages but was not found on PATH")
    res = subprocess.run(
        ["node", NET_SALARY_GRID_SCRIPT, NET_SALARY_PAGES_JSON],
        check=True, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", cwd=SCRIPT_DIR,
    )
    return json.loads(res.stdout)


def _signed_eur(value, lang="en"):
    """'+€1,234' / '−€1,234' (en), '+1.234 €' / '−1.234 €' (es)."""
    return ("+" if value >= 0 else "−") + eur(abs(value), lang)


def _net_salary_regions(entry, names, calc_year, lang="en"):
    regions = entry["regions"]
    ref = next(r for r in regions if r["region"] == "madrid")
    rows = []
    for r in regions:
        rows.append({
            "id": r["region"], "name": names.get(r["region"], r["region"]),
            "net_year": eur(r["annualTaxNet"], lang), "net_month": eur(r["monthlyNet"], lang),
            "irpf": eur(r["irpf"], lang),
            "diff": _signed_eur(r["annualTaxNet"] - ref["annualTaxNet"], lang)
            if r["region"] != "madrid" else tr(lang, "reference"),
            "is_ref": r["region"] == "madrid",
        })
    common = [r for r in regions if r["region"] not in ("ceuta", "melilla")]
    return rows, names.get(common[0]["region"]), names.get(common[-1]["region"]), common[0], common[-1], ref


def net_salary_page_context(kind, item, neighbours, names, calc_year, lang="en"):
    """Everything the amount template shows, computed once and formatted here.
    The sentences (h1, title, description, answer, faqs) are added by
    net_salary_copy() of the page's language, which only sees this dict."""
    amount = item["amount"]
    monthly = kind == "monthly"
    e = item["x12"] if monthly else item
    p12, p14 = e["p12"], e["p14"]
    gross = e["gross"]
    rows, best_name, worst_name, best, worst, ref = _net_salary_regions(e, names, calc_year, lang)
    m_net = p12["annualTaxNet"] / 12
    E = lambda x: eur(x, lang)  # noqa: E731
    ctx = {
        "kind": kind, "amount": amount, "amount_eur": E(amount), "slug": net_salary_slug(kind, amount),
        "amount_label": per_month(E(amount), lang) if monthly else E(amount),
        "crumb_label": tr(lang, "{amount} per month", amount=E(amount)) if monthly else E(amount),
        "gross": E(gross), "gross_month": E(gross / 12),
        "net_month": E(m_net), "net_year": E(p12["annualTaxNet"]),
        "payslip12": E(p12["payslipRegular"]), "payslip14": E(p14["payslipRegular"]),
        "extra14": E(p14["payslipExtra"]),
        "ss": E(p12["ssTotal"]), "irpf": E(p12["irpfTotal"]), "withheld": E(gross - p12["ssTotal"] - p12["netAnnual"]),
        "effective": pct(p12["effectiveRate"], lang=lang),
        "marginal": pct(p12["marginalRate"], lang=lang) if p12["marginalRate"] is not None else None,
        # English always shows two decimals ("15.30%"), other languages trim them.
        "withholding": (ypct(p12["withholdingRate"], 2) if lang == "en"
                        else short_pct(round(p12["withholdingRate"], 2), lang)),
        "employer": E(p12["employerCost"]),
        "refund_value": p12["refund"], "refund": E(abs(p12["refund"])),
        "regions": rows, "best": best_name, "worst": worst_name,
        "best_id": best["region"], "worst_id": worst["region"],
        "best_net": E(best["annualTaxNet"]), "worst_net": E(worst["annualTaxNet"]),
        "spread": E(best["annualTaxNet"] - worst["annualTaxNet"]),
        "ceuta_net": E(next(r for r in e["regions"] if r["region"] == "ceuta")["annualTaxNet"]),
        "query": item["query"], "calc_year": calc_year,
        "prev": neighbours[0], "next": neighbours[1],
    }
    if monthly:
        a14 = item["x14"]["p14"]
        ctx["alt"] = {
            "gross": E(a14["gross"]), "payslip": E(a14["payslipRegular"]), "extra": E(a14["payslipExtra"]),
            "net_year": E(a14["annualTaxNet"]), "net_month": E(a14["annualTaxNet"] / 12),
        }
    ctx.update(lang_copy(lang, "net_salary_copy", net_salary_copy)(ctx))
    return ctx


def net_salary_copy(c):
    """English sentences of a net-salary amount page, from the formatted figures
    in net_salary_page_context. Every lang_<code>.py has the same function."""
    amount, year = c["amount_eur"], c["calc_year"]
    if c["kind"] == "monthly":
        h1 = f"{amount} Gross per Month to Net in Spain ({year}): {c['net_month']}"
        description = (f"{amount} gross a month ({c['gross']} a year) leaves {c['net_month']} net a month in Spain "
                       f"after Social Security and IRPF. Madrid, no dependants. Compare 14 payments and every region.")
        answer = (f"{amount} gross a month, paid in 12 payments, is {c['gross']} a year and leaves about "
                  f"{c['net_month']} net a month in {year}.")
    else:
        h1 = f"{amount} Gross to Net in Spain ({year}): {c['net_month']}/month"
        description = (f"{amount} gross a year leaves {c['net_month']} net a month on 12 payments, or {c['payslip14']} plus "
                       f"two of {c['extra14']} on 14. Madrid, no dependants. Check your region.")
        answer = (f"{amount} gross a year leaves about {c['net_month']} net a month on 12 payments in {year}, "
                  f"or {c['net_year']} a year.")
    return {"h1": h1, "title": h1 + " | Spanified", "description": description, "answer": answer,
            "faqs": net_salary_faqs(c)}


def net_salary_faqs(c):
    a = c["amount_eur"] + (" a month" if c["kind"] == "monthly" else "")
    g = c["gross"]
    refund = (f"Probably. On a {g} salary the payslip withholding is slightly higher than the tax you owe, so the Renta returns about "
              f"{c['refund']} a year in Madrid." if c["refund_value"] > 0 else
              f"Probably not. On a {g} salary the payslip withholding is slightly lower than the tax you owe, so expect to pay about "
              f"{c['refund']} with the Renta in Madrid.")
    if abs(c["refund_value"]) < 1:
        refund = f"Roughly break-even. On a {g} salary the payslip withholding is almost exactly the tax you owe in Madrid."
    return [
        (f"How much is {a} gross after tax in Spain?",
         f"{g} gross a year leaves {c['net_year']} net a year, about {c['net_month']} a month on 12 payments, after "
         f"{c['ss']} of employee Social Security and {c['irpf']} of IRPF ({c['calc_year']} rules, Madrid, no dependants, permanent contract)."),
        (f"Is it better to get 12 or 14 payments on {g}?",
         f"The yearly total is the same. On 12 payments you get {c['payslip12']} a month on your payslip. On 14 payments you get "
         f"{c['payslip14']} for 12 months plus two extra payslips of {c['extra14']}, usually in June and December."),
        (f"Which region pays the least tax on {g}?",
         f"Ceuta and Melilla pay least because they only owe 40% of the IRPF ({c['ceuta_net']} net a year). Among the other regions "
         f"{c['best']} leaves the most ({c['best_net']}) and {c['worst']} the least ({c['worst_net']}), a gap of {c['spread']} a year."),
        (f"Will I get a Renta refund on {g}?", refund + " The result depends on your region and family situation, so use the calculator for your own case."),
    ]


def render_net_salary_pages(env, grid=None, langs=tuple(LANGS)):
    """Render calculators/net-salary-{N}-euros[-per-month].html for every amount,
    in every language (<lang>/calculators/).

    Figures come from scripts/net-salary-grid.mjs (the browser calculator modules run in
    node), so the tax engine stays a single source of truth. Raises when node is missing:
    the build must never silently drop these pages from the sitemap.
    Returns the English URL paths (e.g. "/calculators/net-salary-30000-euros").
    """
    import glob

    calc_dir = os.path.join(OUT_DIR, "calculators")
    os.makedirs(calc_dir, exist_ok=True)
    # Clear stale pages so removed amounts don't linger.
    for path in glob.glob(os.path.join(calc_dir, "net-salary-*-euros*.html")):
        os.remove(path)

    grid = grid or compute_net_salary_grid()
    calc_year = CALC_YEAR
    template = env.get_template("calculator-net-salary-amount.html")
    urls = []
    for lang in langs:
        out_dir = lang_out_dir(lang, "calculators")
        os.makedirs(out_dir, exist_ok=True)
        if lang != "en":
            for path in glob.glob(os.path.join(out_dir, "net-salary-*-euros*.html")):
                os.remove(path)
        names = net_salary_region_names(lang)
        links = net_salary_links(lang=lang)
        count = 0
        for kind in ("annual", "monthly"):
            items = grid[kind]
            for i, item in enumerate(items):
                def nb(j):
                    if 0 <= j < len(items):
                        label = eur(items[j]["amount"], lang)
                        return {"label": per_month(label, lang) if kind == "monthly" else label,
                                "slug": net_salary_slug(kind, items[j]["amount"])}
                    return None
                ctx = net_salary_page_context(kind, item, (nb(i - 1), nb(i + 1)), names, calc_year, lang)
                path = f"/calculators/{ctx['slug']}"
                crumbs = [
                    {"name": tr(lang, "Home"), "url": localize(lang, "/")},
                    {"name": tr(lang, "Net Salary Calculator"), "url": localize(lang, "/calculators/net-salary")},
                    {"name": ctx["crumb_label"], "url": lang_path(lang, path), "current": True},
                ]
                page_url = SITE_URL + lang_path(lang, path)
                og_summary = tr(lang, "{net} net a year  •  {rate} effective rate",
                                net=ctx["net_year"], rate=ctx["effective"])
                og_image = calculator_og_image(lang, ctx["slug"], ctx["h1"], og_summary)
                output = template.render(
                    p=ctx, crumbs=crumbs, js_version=js_version(), calc_year=calc_year, og_image=og_image,
                    page_lang=lang, page_url=page_url, alt_path=path,
                    share=share_links(page_url, ctx["title"]), ns_links=links, current_slug=ctx["slug"],
                    build_date=datetime.now().strftime("%Y-%m-%d"),
                )
                with open(os.path.join(out_dir, ctx["slug"] + ".html"), "w", encoding="utf-8") as fh:
                    fh.write(output)
                count += 1
                if lang == "en":
                    urls.append(path)
        print(f"  wrote {count} net salary amount pages ({lang})")
    return urls


RENTAL_YIELD_PAGES_JSON = os.path.join(SCRIPT_DIR, "data", "rental-yield-pages.json")
RENTAL_YIELD_GRID_SCRIPT = os.path.join(SCRIPT_DIR, "scripts", "rental-yield-grid.mjs")
RENTAL_YIELD_TEMPLATE = os.path.join(TEMPLATES_DIR, "calculator-rental-yield.html")


def rental_yield_slug(price):
    """URL slug (flat sibling of /calculators/rental-yield) for a purchase-price page."""
    return f"rental-yield-{price}-euros-property"


def ypct(x, digits=1, lang="en"):
    """Format a yield already expressed in percent: 3.577 -> '3.6%' (en) / '3,6 %' (es)."""
    return LANGS[lang].percent.format(n=number(x, digits, lang))


def short_pct(x, lang="en"):
    """Percent without trailing zeros: 6.5 -> '6.5%' (en) / '6,5 %' (es)."""
    return LANGS[lang].percent.format(n=f"{x:g}".replace(".", LANGS[lang].decimal))


def load_rental_yield_pages():
    """Price list and reference assumptions for the programmatic rental-yield pages."""
    with open(RENTAL_YIELD_PAGES_JSON, encoding="utf-8") as fh:
        return json.load(fh)


def rental_yield_links(pages=None, lang="en"):
    """Link-grid items for partials/rental-yield-links.html."""
    pages = pages or load_rental_yield_pages()
    return [
        {"amount": p, "slug": rental_yield_slug(p), "label": eur(p, lang),
         "title": tr(lang, "Rental yield on a {amount} property in Spain", amount=eur(p, lang))}
        for p in pages["prices"]
    ]


def rental_yield_region_names(lang="en"):
    """Region id -> display name, parsed from the hub's <select id="f-regionId"> (single mapping)."""
    return {k: tr(lang, v) for k, v in select_options(RENTAL_YIELD_TEMPLATE, "f-regionId").items()}


def compute_rental_yield_grid():
    """Run scripts/rental-yield-grid.mjs with node; fails loudly when node or the script is missing."""
    import subprocess

    if shutil.which("node") is None:
        raise RuntimeError("node is required to build the rental yield pages but was not found on PATH")
    res = subprocess.run(
        ["node", RENTAL_YIELD_GRID_SCRIPT, RENTAL_YIELD_PAGES_JSON],
        check=True, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", cwd=SCRIPT_DIR,
    )
    return json.loads(res.stdout)


def rental_yield_page_context(item, neighbours, names, calc_year, ref_pct, lang="en"):
    """Everything the rental-yield amount template shows, computed once and formatted here;
    rental_yield_copy() of the page's language adds the sentences."""
    E = lambda x: eur(x, lang)  # noqa: E731
    P = lambda x, d=1: ypct(x, d, lang)  # noqa: E731
    G = lambda x: short_pct(x, lang)  # noqa: E731
    price = item["amount"]
    res, eu, non_eu = item["byStatus"]["resident"], item["byStatus"]["non_resident_eu"], item["byStatus"]["non_resident_non_eu"]
    madrid = next(r for r in item["regions"] if r["region"] == "madrid")
    targets = [{
        "label": G(t["targetPct"]), "rent": E(t["resident"]["rent"]), "annual": E(t["resident"]["annualRent"]),
        "net_res": P(t["resident"]["netYield"]), "net_eu": P(t["non_resident_eu"]["netYield"]),
        "net_non_eu": P(t["non_resident_non_eu"]["netYield"]), "is_ref": t["targetPct"] == ref_pct,
    } for t in item["targets"]]
    by_net = sorted(item["regions"], key=lambda r: -r["netYield"])

    def diff(r):
        if r["region"] == "madrid":
            return tr(lang, "reference")
        d = f"{r['netYield'] - madrid['netYield']:+.2f}".replace("-", "−").replace(".", LANGS[lang].decimal)
        return LANGS[lang].points.format(n=d)

    rows = [{
        "name": names.get(r["region"], r["region"]), "tax": E(r["purchaseTax"]), "upfront": E(r["totalInvestment"]),
        "net": P(r["netYield"], 2), "diff": diff(r),
        "is_ref": r["region"] == "madrid", "up": r["region"] != "madrid" and r["netYield"] > madrid["netYield"],
        "down": r["region"] != "madrid" and r["netYield"] < madrid["netYield"],
    } for r in by_net]
    common = [r for r in by_net if r["region"] not in ("ceuta", "melilla")]
    cheapest = min(common, key=lambda r: r["totalInvestment"])
    dearest = max(common, key=lambda r: r["totalInvestment"])
    rent6 = next(t for t in item["targets"] if t["targetPct"] == 6)["resident"]["rent"] if any(t["targetPct"] == 6 for t in item["targets"]) else None
    ctx = {
        "amount": price, "slug": rental_yield_slug(price), "amount_label": E(price), "calc_year": calc_year,
        "ref_pct": G(ref_pct), "rent": E(item["refRent"]), "annual_rent": E(res["annualRent"]),
        "gross": P(res["grossYield"]), "net_res": P(res["netYield"]), "net_eu": P(eu["netYield"]), "net_non_eu": P(non_eu["netYield"]),
        "cash_flow": E(res["monthlyCashFlow"]), "irr": P(res["irr"]),
        "tax_madrid": E(res["purchaseTax"]), "closing": E(res["closingCosts"]), "upfront": E(res["totalInvestment"]),
        "ibi": E(item["costs"]["annualIBI"]), "community": E(item["costs"]["monthlyCommunity"]),
        "noi": E(res["firstYearNOI"]), "tax_res": E(res["firstYearTax"]), "tax_eu": E(eu["firstYearTax"]), "tax_non_eu": E(non_eu["firstYearTax"]),
        "rent6": E(rent6) if rent6 else None,
        "targets": targets, "regions": rows,
        "cheapest_id": cheapest["region"], "dearest_id": dearest["region"],
        "cheapest_name": names.get(cheapest["region"], cheapest["region"]), "cheapest_upfront": E(cheapest["totalInvestment"]),
        "dearest_name": names.get(dearest["region"], dearest["region"]), "dearest_upfront": E(dearest["totalInvestment"]),
        "best_name": names.get(common[0]["region"]), "best_net": P(common[0]["netYield"], 2),
        "worst_name": names.get(common[-1]["region"]), "worst_net": P(common[-1]["netYield"], 2),
        "query": item["query"], "prev": neighbours[0], "next": neighbours[1],
    }
    ctx.update(lang_copy(lang, "rental_yield_copy", rental_yield_copy)(ctx))
    return ctx


def rental_yield_copy(c):
    """English sentences of a rental-yield amount page (see net_salary_copy)."""
    price, year = c["amount_label"], c["calc_year"]
    return {
        "h1": f"Rental Yield on a {price} Property in Spain ({year})",
        "title": f"{price} Property in Spain: Rental Yield and Rent Needed ({year}) | Spanified",
        "description": (f"A {price} flat renting for {c['rent']} a month is a {c['gross']} gross yield and about "
                        f"{c['net_res']} net after costs and tax in Madrid. Rent needed for 4% to 8%, by tax status and region."),
        "answer": (f"A {price} flat renting for {c['rent']} a month is a {c['gross']} gross yield, about "
                   f"{c['net_res']} net after costs and tax for a resident in Madrid"
                   + (f". To reach 6% gross you need {c['rent6']} a month." if c["rent6"] else ".")),
        "faqs": rental_yield_faqs(c),
    }


def rental_yield_faqs(c):
    a = c["amount_label"]
    return [
        (f"What rent do I need for a good yield on a {a} property?",
         "Annual rent = price × target gross yield. On " + a + ": " + "; ".join(
             f"{t['label']} needs {t['rent']} a month" for t in c["targets"]) + ". Net yield is lower because of vacancy, IBI, community fees, insurance, maintenance and tax."),
        (f"What is the net rental yield on a {a} property in Spain?",
         f"At {c['rent']} a month ({c['gross']} gross) the net yield is {c['net_res']} for a Spanish resident, {c['net_eu']} for an EU/EEA non-resident "
         f"and {c['net_non_eu']} for a non-resident outside the EU/EEA, who is taxed on gross rent. The figures assume a Madrid resale flat, "
         f"IBI of {c['ibi']} a year, a community fee of {c['community']} a month, 5% vacancy and 5% maintenance, with no mortgage."),
        (f"How much cash do I need to buy a {a} property in Spain?",
         f"In Madrid, {c['tax_madrid']} of ITP and about {c['closing']} of closing costs bring the total to {c['upfront']}. Across the mainland regions the total ranges "
         f"from {c['cheapest_upfront']} in {c['cheapest_name']} to {c['dearest_upfront']} in {c['dearest_name']}, because the transfer tax differs by region."),
        (f"Is a {c['gross']} gross yield good in Spain?",
         f"It is close to the national average gross yield of about 5.5% (Global Property Guide, Q3 2026). After costs and tax it is {c['net_res']} net on {a}, "
         f"so compare flats on net yield, not on the headline figure in the listing."),
    ]


def render_rental_yield_pages(env, grid=None, langs=tuple(LANGS)):
    """Render calculators/rental-yield-{N}-euros-property.html for every purchase price.

    Figures come from scripts/rental-yield-grid.mjs (the browser calculator modules run in
    node), so the yield engine stays a single source of truth. Raises when node is missing.
    Returns the English URL paths (e.g. "/calculators/rental-yield-200000-euros-property").
    """
    import glob

    calc_dir = os.path.join(OUT_DIR, "calculators")
    os.makedirs(calc_dir, exist_ok=True)
    for path in glob.glob(os.path.join(calc_dir, "rental-yield-*-euros-property.html")):
        os.remove(path)

    grid = grid or compute_rental_yield_grid()
    config = load_rental_yield_pages()
    calc_year = CALC_YEAR
    template = env.get_template("calculator-rental-yield-amount.html")
    items = grid["prices"]
    urls = []
    for lang in langs:
        out_dir = lang_out_dir(lang, "calculators")
        os.makedirs(out_dir, exist_ok=True)
        if lang != "en":
            for path in glob.glob(os.path.join(out_dir, "rental-yield-*-euros-property.html")):
                os.remove(path)
        names = rental_yield_region_names(lang)
        links = rental_yield_links(lang=lang)
        for i, item in enumerate(items):
            def nb(j):
                if 0 <= j < len(items):
                    return {"label": eur(items[j]["amount"], lang), "slug": rental_yield_slug(items[j]["amount"])}
                return None
            ctx = rental_yield_page_context(item, (nb(i - 1), nb(i + 1)), names, calc_year, config["referenceGrossPct"], lang)
            path = f"/calculators/{ctx['slug']}"
            crumbs = [
                {"name": tr(lang, "Home"), "url": localize(lang, "/")},
                {"name": tr(lang, "Rental Yield Calculator"), "url": localize(lang, "/calculators/rental-yield")},
                {"name": ctx["amount_label"], "url": lang_path(lang, path), "current": True},
            ]
            page_url = SITE_URL + lang_path(lang, path)
            og_image = calculator_og_image(lang, ctx["slug"], ctx["h1"],
                                           tr(lang, "{gross} gross  •  {net} net yield", gross=ctx["gross"], net=ctx["net_res"]))
            output = template.render(
                p=ctx, crumbs=crumbs, js_version=js_version(), calc_year=calc_year, og_image=og_image,
                page_lang=lang, page_url=page_url, alt_path=path,
                share=share_links(page_url, ctx["title"]), ry_links=links, current_slug=ctx["slug"],
                build_date=datetime.now().strftime("%Y-%m-%d"),
            )
            with open(os.path.join(out_dir, ctx["slug"] + ".html"), "w", encoding="utf-8") as fh:
                fh.write(output)
            if lang == "en":
                urls.append(path)
        print(f"  wrote {len(items)} rental yield amount pages ({lang})")
    return urls


AUTONOMO_PAGES_JSON = os.path.join(SCRIPT_DIR, "data", "autonomo-pages.json")
AUTONOMO_GRID_SCRIPT = os.path.join(SCRIPT_DIR, "scripts", "autonomo-grid.mjs")
AUTONOMO_TEMPLATE = os.path.join(TEMPLATES_DIR, "calculator-autonomo.html")


def autonomo_slug(kind, amount):
    """URL slug (flat sibling of /calculators/autonomo-tax) for a revenue or a take-home-per-month page."""
    return f"autonomo-tax-{amount}-euros" if kind == "revenue" else f"autonomo-take-home-{amount}-euros-per-month"


def load_autonomo_pages():
    """Amount lists for the programmatic autónomo pages (data/autonomo-pages.json)."""
    with open(AUTONOMO_PAGES_JSON, encoding="utf-8") as fh:
        return json.load(fh)


def autonomo_links(pages=None, lang="en"):
    """Link-grid items for partials/autonomo-links.html (revenue and take-home chips)."""
    pages = pages or load_autonomo_pages()
    return {
        "revenue": [
            {"amount": a, "slug": autonomo_slug("revenue", a), "label": eur(a, lang),
             "title": tr(lang, "Autónomo net pay on {amount} a year in Spain", amount=eur(a, lang))}
            for a in pages["revenue"]
        ],
        "monthly": [
            {"amount": m, "slug": autonomo_slug("monthly", m), "label": per_month(eur(m, lang), lang),
             "title": tr(lang, "What an autónomo must earn to take home {amount} a month", amount=eur(m, lang))}
            for m in pages["monthly"]
        ],
    }


def autonomo_region_names(lang="en"):
    """Region id -> display name, parsed from the hub's <select id="f-region"> (single mapping)."""
    return {k: tr(lang, v) for k, v in select_options(AUTONOMO_TEMPLATE, "f-region").items()}


def compute_autonomo_grid():
    """Run scripts/autonomo-grid.mjs with node; fails loudly when node or the script is missing."""
    import subprocess

    if shutil.which("node") is None:
        raise RuntimeError("node is required to build the autónomo pages but was not found on PATH")
    res = subprocess.run(
        ["node", AUTONOMO_GRID_SCRIPT, AUTONOMO_PAGES_JSON],
        check=True, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", cwd=SCRIPT_DIR,
    )
    return json.loads(res.stdout)


def autonomo_page_context(kind, item, neighbours, names, calc_year, lang="en"):
    """Everything the autónomo amount template shows, computed once and formatted here;
    autonomo_copy() of the page's language adds the sentences."""
    E = lambda x: eur(x, lang)  # noqa: E731
    monthly = kind == "monthly"
    amount = item["amount"]
    e, t = item["established"], item["tarifaPlana"]
    revenue = e["revenue"]
    regions = item["regions"]
    ref = next(r for r in regions if r["region"] == "madrid")
    rows = [{
        "name": names.get(r["region"], r["region"]),
        "net_year": E(r["netYear"]), "net_month": E(r["netMonth"]), "irpf": E(r["irpf"]),
        "diff": tr(lang, "reference") if r["region"] == "madrid" else _signed_eur(r["netYear"] - ref["netYear"], lang),
        "is_ref": r["region"] == "madrid",
    } for r in regions]
    common = [r for r in regions if r["region"] not in ("ceuta", "melilla")]
    best, worst = common[0], common[-1]
    ceuta = next(r for r in regions if r["region"] == "ceuta")
    rev_label, rev_month = E(revenue), E(revenue / 12)
    ctx = {
        "kind": kind, "amount": amount, "slug": autonomo_slug(kind, amount), "calc_year": calc_year,
        "revenue": rev_label, "revenue_month": rev_month,
        "quota": E(e["monthlyQuota"]), "quota_year": E(e["annualSS"]), "bracket": e["bracketId"],
        "irpf": E(e["irpfTotal"]), "irpf_month": E(e["irpfTotal"] / 12),
        "irpf_deduction": E(e["irpfDeduction"]), "personal_minimum": E(e["personalMinimum"]),
        "irpf_base": E(e["irpfBase"]),
        "burden": E(e["totalBurden"]), "burden_rate": pct(e["effectiveTotalRate"], lang=lang),
        "irpf_rate": pct(e["effectiveIrpfRate"], lang=lang),
        "net_year": E(e["netYear"]), "net_month": E(e["netMonth"]),
        "tp_net_year": E(t["netYear"]), "tp_net_month": E(t["netMonth"]), "tp_irpf": E(t["irpfTotal"]),
        "tp_gain_month": E(t["netMonth"] - e["netMonth"]), "tp_ss_year": E(t["annualSS"]),
        "regions": rows, "best": names.get(best["region"]), "worst": names.get(worst["region"]),
        "best_id": best["region"], "worst_id": worst["region"],
        "best_net": E(best["netYear"]), "worst_net": E(worst["netYear"]),
        "spread": E(best["netYear"] - worst["netYear"]), "ceuta_net": E(ceuta["netYear"]),
        "prev": neighbours[0], "next": neighbours[1],
    }
    if monthly:
        target = E(amount)
        ctx.update({
            "amount_label": per_month(target, lang),
            "crumb_label": tr(lang, "Take home {amount} a month", amount=target),
            "query": f"aut_r={revenue}", "target": target,
            "tp_needed": E(item["neededTarifaPlana"]), "tp_needed_month": E(item["neededTarifaPlana"] / 12),
            "tp_saving": E(item["needed"] - item["neededTarifaPlana"]),
            "example_costs": E(500), "example_invoice": E(revenue / 12 + 500),
        })
    else:
        ctx.update({
            "amount_label": rev_label, "crumb_label": rev_label,
            "query": f"aut_r={revenue}",
        })
    ctx.update(lang_copy(lang, "autonomo_copy", autonomo_copy)(ctx))
    return ctx


def autonomo_copy(c):
    """English sentences of an autónomo amount page (see net_salary_copy)."""
    r, year = c["revenue"], c["calc_year"]
    if c["kind"] == "monthly":
        h1 = f"Take Home {c['target']} a Month as an Autónomo (Spain {year}): Earn {r} a Year"
        answer = (f"To take home {c['target']} a month as an established autónomo in Madrid in {year}, you need about "
                  f"{r} of annual net revenue ({c['revenue_month']} a month), before {c['quota']} a month of Social Security and {c['irpf']} a year of IRPF.")
        description = (f"A freelance autónomo needs about {r} a year in net revenue ({c['revenue_month']} a month) to keep {c['target']} a month after "
                       f"Social Security and IRPF in Spain ({year}). Tarifa plana first year: {c['tp_needed']}.")
    else:
        h1 = f"Autónomo on {r} a Year in Spain ({year}): {c['net_month']}/month Net"
        answer = (f"An established autónomo in Madrid with {r} of annual net revenue keeps about {c['net_month']} a month "
                  f"({c['net_year']} a year) in {year}, after {c['quota_year']} of Social Security and {c['irpf']} of IRPF.")
        description = (f"{r} of annual net revenue leaves a self-employed autónomo {c['net_month']} a month in Spain ({year}) after "
                       f"{c['quota']}/month Social Security and {c['irpf']} IRPF. First year on tarifa plana: {c['tp_net_month']} a month.")
    return {"h1": h1, "title": h1 + " | Spanified", "description": description, "answer": answer,
            "faqs": autonomo_faqs(c)}


def autonomo_faqs(c):
    r, y = c["revenue"], c["calc_year"]
    region_q = f"Which region is cheapest for an autónomo with {r}?"
    region_a = (f"Ceuta and Melilla pay least because residents owe only 40% of the IRPF on income earned there ({c['ceuta_net']} net a year at {r}). Among the other regions "
                f"{c['best']} leaves the most ({c['best_net']}) and {c['worst']} the least ({c['worst_net']}), a gap of {c['spread']} a year. Social Security is the same everywhere.")
    tp_a = (f"In the first 12 months a new autónomo pays the €80 tarifa plana plus the MEI levy (about €88.65 a month), so Social Security is {c['tp_ss_year']} a year instead of {c['quota_year']}. "
            f"At {r} that is about {c['tp_net_month']} a month net instead of {c['net_month']}, {c['tp_gain_month']} more each month. After the first year the quota follows your income bracket.")
    if c["kind"] == "monthly":
        return [
            (f"How much must an autónomo earn to take home {c['target']} a month in Spain?",
             f"About {r} a year ({c['revenue_month']} a month) of net revenue, meaning income after your business expenses and before Social Security and IRPF. "
             f"From that you pay {c['quota']} a month of quota (bracket {c['bracket']}) and {c['irpf']} a year of IRPF ({y} rules, established autónomo, Madrid, no dependants)."),
            (f"How much should I invoice to take home {c['target']} a month?",
             f"Add your business expenses to the {c['revenue_month']} a month of net revenue, then add IVA if you charge it. For example, with {c['example_costs']} a month of costs "
             f"you would invoice about {c['example_invoice']} a month before IVA. The calculator takes net revenue, so deduct expenses before you enter your own figure."),
            (f"Is it easier to reach {c['target']} a month on tarifa plana?",
             f"Yes. During the first 12 months you need only {c['tp_needed']} a year ({c['tp_needed_month']} a month), {c['tp_saving']} less than the {r} an established autónomo needs, because the quota is about €88.65 a month (€80 plus the MEI levy). "
             f"From month 13 the regular quota applies."),
            (f"Does the region change what I take home from {r} of net revenue?",
             region_a),
        ]
    return [
        (f"How much tax does an autónomo pay on {r} in Spain?",
         f"At {r} of annual net revenue an established autónomo in Madrid pays {c['quota_year']} of Social Security ({c['quota']} a month, bracket {c['bracket']}) and {c['irpf']} of IRPF, "
         f"{c['burden']} in total or {c['burden_rate']} of revenue ({y} rules, no dependants, age 35)."),
        (f"How much does an autónomo keep from {r} a year?",
         f"About {c['net_year']} a year, or {c['net_month']} a month, after Social Security and IRPF. Net revenue here means income after business expenses, before Social Security and IRPF. "
         f"IRPF is calculated on {c['irpf_base']} after Social Security and a {c['irpf_deduction']} allowance, less the {c['personal_minimum']} personal minimum."),
        (f"Does tarifa plana change the numbers at {r}?", tp_a),
        (region_q, region_a),
    ]


def render_autonomo_pages(env, grid=None, langs=tuple(LANGS)):
    """Render calculators/autonomo-tax-{N}-euros.html and autonomo-take-home-{N}-euros-per-month.html.

    Figures come from scripts/autonomo-grid.mjs (the browser calculator modules run in node),
    so the tax engine stays a single source of truth. Raises when node is missing: the build
    must never silently drop these pages from the sitemap.
    Returns the English URL paths (e.g. "/calculators/autonomo-tax-30000-euros").
    """
    import glob

    calc_dir = os.path.join(OUT_DIR, "calculators")
    os.makedirs(calc_dir, exist_ok=True)
    # Clear stale pages so removed amounts don't linger.
    for path in glob.glob(os.path.join(calc_dir, "autonomo-*-euros*.html")):
        os.remove(path)

    grid = grid or compute_autonomo_grid()
    calc_year = CALC_YEAR
    template = env.get_template("calculator-autonomo-amount.html")
    urls = []
    for lang in langs:
        out_dir = lang_out_dir(lang, "calculators")
        os.makedirs(out_dir, exist_ok=True)
        if lang != "en":
            for path in glob.glob(os.path.join(out_dir, "autonomo-*-euros*.html")):
                os.remove(path)
        names = autonomo_region_names(lang)
        links = autonomo_links(lang=lang)
        count = 0
        for kind in ("revenue", "monthly"):
            items = grid[kind]
            for i, item in enumerate(items):
                def nb(j):
                    if 0 <= j < len(items):
                        label = eur(items[j]["amount"], lang)
                        return {"label": per_month(label, lang) if kind == "monthly" else label,
                                "slug": autonomo_slug(kind, items[j]["amount"])}
                    return None
                ctx = autonomo_page_context(kind, item, (nb(i - 1), nb(i + 1)), names, calc_year, lang)
                path = f"/calculators/{ctx['slug']}"
                crumbs = [
                    {"name": tr(lang, "Home"), "url": localize(lang, "/")},
                    {"name": tr(lang, "Autónomo Tax Calculator"), "url": localize(lang, "/calculators/autonomo-tax")},
                    {"name": ctx["crumb_label"], "url": lang_path(lang, path), "current": True},
                ]
                page_url = SITE_URL + lang_path(lang, path)
                og_summary = tr(lang, "Cuota {quota} a month  •  {rate} total burden",
                                quota=ctx["quota"], rate=ctx["burden_rate"])
                og_image = calculator_og_image(lang, ctx["slug"], ctx["h1"], og_summary)
                output = template.render(
                    p=ctx, crumbs=crumbs, js_version=js_version(), calc_year=calc_year, og_image=og_image,
                    page_lang=lang, page_url=page_url, alt_path=path,
                    share=share_links(page_url, ctx["title"]), au_links=links, current_slug=ctx["slug"],
                    build_date=datetime.now().strftime("%Y-%m-%d"),
                )
                with open(os.path.join(out_dir, ctx["slug"] + ".html"), "w", encoding="utf-8") as fh:
                    fh.write(output)
                count += 1
                if lang == "en":
                    urls.append(path)
        print(f"  wrote {count} autónomo amount pages ({lang})")
    return urls


def render_quizzes(env, proof=None, latest_url=None, lang="en"):
    """Render quiz pages from load_quizzes(lang) (multi-quiz ready).

    ``proof`` is the social-proof dict from render_static (total_issues /
    first_issue, same data /subscribe shows) so the gate can render a live
    "N daily editions" line; pages fall back to a static default in the
    template when it is absent.

    Per quiz <slug>: quiz/<slug>.html (app), quiz/<slug>-subscribed.html
    (legacy Brevo confirmation snippet, kept for old links, noindex),
    quiz/<slug>-success.html (post double-opt-in page, noindex),
    quiz/<slug>-result-<persona>.html (per-persona share landing, noindex
    until launch). Only quiz/<slug> is indexable and in the sitemap.
    Other languages write the same set under <lang>/quiz/ with page_lang;
    only quiz/<slug> has hreflang links, the flow pages are noindex and link
    their own language's pages.
    """
    import json as _json

    cards = load_quiz_cards(lang=lang)
    for quiz in load_quizzes(lang):
        slug = quiz["slug"]
        others = [c for c in cards if c.get("slug") != slug]
        quiz_img = functools.partial(quiz_image, lang, slug)
        if lang != "en":  # quiz.js and the success page read result.image
            quiz = dict(quiz, results=[dict(r, image=quiz_img(f"og-quiz-{r['slug']}.jpg"))
                                       for r in quiz.get("results", [])])
        quiz_json = _json.dumps(quiz)
        quiz_base = lang_path(lang, f"/quiz/{slug}")
        base = f"{SITE_URL}{quiz_base}"
        share = share_links(
            base,
            tr(lang, "{title} — Spanified", title=quiz["title"]),
            tr(lang, "{title} — 10 questions, 2 minutes, half of it really happened in Spain. Take the quiz:",
               title=quiz["title"]),
        )
        crumbs = [
            {"name": tr(lang, "Home"), "url": localize(lang, "/")},
            {"name": tr(lang, "Quiz"), "url": quiz_base, "current": True},
        ]
        ctx = dict(
            quiz=quiz, quiz_json=quiz_json, crumbs=crumbs,
            js_version=js_version(), share=share, proof=proof,
            other_quizzes=others, latest_digest_url=latest_url,
            page_lang=lang, quiz_base=quiz_base, quiz_img=quiz_img,
        )
        pages = [
            ("quiz.html", f"quiz/{slug}.html", f"/quiz/{slug}"),
            ("quiz-subscribed.html", f"quiz/{slug}-subscribed.html", None),
            ("quiz-success.html", f"quiz/{slug}-success.html", None),
        ]
        for template_name, rel_dest, alt_path in pages:
            output = env.get_template(template_name).render(
                alt_path=alt_path, switch_path="/" + rel_dest[:-len(".html")], **ctx)
            dest = lang_out_dir(lang, rel_dest)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as out:
                out.write(output)
            print(f"  wrote {LANGS[lang].dir}{rel_dest}")

        # Per-persona share landing pages (static, OG-scrapeable).
        result_template = env.get_template("quiz-result.html")
        for result in quiz.get("results", []):
            result_url = f"{base}-result-{result['slug']}"
            share_text = result.get('shareText', f"{result['title']} — {quiz['title']} — Spanified")
            first_para = (result.get('text') or '').split('\n\n')[0].strip()
            share_long = f"{share_text}\n\n{first_para}" if first_para else share_text
            result_share = share_links(result_url, share_text, share_long)
            result_ctx = dict(
                quiz=quiz,
                quiz_img=quiz_img,
                result=result,
                all_results=quiz.get("results", []),
                friend_score=None,
                share=result_share,
                crumbs=crumbs,
                other_quizzes=others,
                page_lang=lang,
                quiz_base=quiz_base,
                switch_path=f"/quiz/{slug}-result-{result['slug']}",
            )
            dest_path = f"quiz/{slug}-result-{result['slug']}.html"
            output = result_template.render(**result_ctx)
            dest = lang_out_dir(lang, dest_path)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as out:
                out.write(output)
            print(f"  wrote {LANGS[lang].dir}{dest_path}")


def attach_related(digests, limit=2):
    """Attach same-category 'More news' links to every story.

    Only stories from strictly older digests (newest first,
    /archive/<date>#news-N). Same-digest siblings are excluded.
    Within one digest, links are dealt out without repetition: if two
    stories share a category, the second one gets the next batch,
    reaching deeper into the archive.
    Stories with no same-category peers get an empty list (block not rendered).
    """
    for i, digest in enumerate(digests):
        stories = digest.get("stories", [])
        used = set()  # urls already dealt out within this digest
        for pos, item in enumerate(stories, start=1):
            cat = (item.get("category") or "").lower()
            if not cat:
                item["related"] = []
                continue
            related = []
            # Only older digests (list is newest-first), newest first.
            for older in digests[i + 1:]:
                for k, other in enumerate(older.get("stories", []), start=1):
                    if (other.get("category") or "").lower() != cat:
                        continue
                    title = other.get("title", "")
                    if not title:
                        continue
                    url = f"{older['url']}#news-{k}"
                    if url in used:
                        continue
                    related.append({"title": title, "url": url})
                    if len(related) >= limit:
                        break
                if len(related) >= limit:
                    break
            item["related"] = related[:limit]
            used.update(r["url"] for r in item["related"])


def attach_guides(digests, articles):
    """Attach an 'Explainer' link to stories that mention a guide's topic.

    Each article can list comma-separated `story_keywords` in its front
    matter; a story whose title or body contains one of them (whole
    words, case-insensitive) links to that article. Optional
    `story_categories` limits matching to stories in those categories.
    The article matching the most distinct keywords wins; ties go to the
    earlier one in `articles` order. Stories with no match get None.
    The link is the English path; digest.html localizes it. A translated
    digest is matched against the articles of its own language.
    """
    patterns = _keyword_patterns(articles, "story_keywords", "story_categories")
    for digest in digests:
        for item in digest.get("stories", []):
            best = _best_matches(item, patterns)
            item["guide"] = ({"title": best[0]["title"], "url": best[0].get("path", best[0]["url"])}
                             if best else None)


def _keyword_patterns(entries, kw_key, cat_key):
    """(hit counter, categories, entry) for entries that list keywords."""
    return [(_keyword_counter(e[kw_key], e.get("lang", "en")), [c.lower() for c in e.get(cat_key) or []], e)
            for e in entries if e.get(kw_key)]


def _keyword_counter(keywords, lang):
    """Function counting how many distinct keywords a text contains (whole
    words, case-insensitive). An inflected language defines keyword_pattern()
    in lang_<code>.py, so its keywords match in every case and number."""
    stem = getattr(LANGS[lang].copy, "keyword_pattern", None)
    if stem:
        # Two forms of one word give the same pattern and count once.
        patterns = [re.compile(rf"\b(?:{p})\b", re.I) for p in dict.fromkeys(map(stem, keywords))]
        return lambda text: sum(1 for rx in patterns if rx.search(text))
    rx = re.compile(r"\b(?:" + "|".join(re.escape(k) for k in keywords) + r")\b", re.I)
    return lambda text: len({m.lower() for m in rx.findall(text)})


def _best_matches(item, patterns):
    """Entries whose keywords hit the story, most distinct hits first (stable)."""
    text = f"{item.get('title', '')} {item.get('body', '')}"
    cat = (item.get("category") or "").lower()
    scored = []
    for count_hits, cats, entry in patterns:
        if cats and cat not in cats:
            continue
        hits = count_hits(text)
        if hits:
            scored.append((hits, entry))
    scored.sort(key=lambda s: -s[0])
    return [e for _, e in scored]


# Calculators linked from digest stories ("Calculator: …" line). Order breaks
# ties, so more specific tools come first. `anchors` vary the link text
# across editions; the choice is deterministic per (edition, tool).
STORY_TOOLS = [
    {"url": "/calculators/autonomo-tax",
     "keywords": ["autónomo", "autónomos", "autonomo", "autonomos", "self-employed", "freelancer",
                  "freelancers", "cuota de autónomos", "RETA", "tarifa plana"],
     "anchors": ["Autónomo tax calculator: your quota and IRPF",
                 "work out what you'd pay as an autónomo",
                 "self-employed in Spain: estimate your net income"]},
    {"url": "/calculators/electricity-bill",
     "keywords": ["electricity bill", "electricity bills", "power bill", "power bills", "electricity price",
                  "electricity prices", "price of electricity", "electricity tariff", "electricity tariffs",
                  "PVPC", "regulated tariff", "energy bill", "energy bills"],
     "anchors": ["Electricity bill calculator: PVPC vs fixed tariffs",
                 "check what your electricity bill should be",
                 "compare your power bill with the PVPC"]},
    {"url": "/calculators/rental-yield",
     "keywords": ["rental yield", "rental yields", "landlord", "landlords", "rental income", "buy-to-let",
                  "tourist flat", "tourist flats", "tourist rental", "tourist rentals", "holiday let",
                  "holiday lets", "rent prices", "rental prices", "rental market", "rent control"],
     "categories": ["property", "housing", "economy", "taxes"],
     "anchors": ["Rental yield calculator: net yield after tax",
                 "does a rental flat in Spain pay off?",
                 "work out net rental yield and cash flow"]},
    {"url": "/calculators/property-buying-cost",
     "keywords": ["house prices", "home prices", "housing prices", "property prices", "mortgage", "mortgages",
                  "homebuyers", "home buyers", "buying a home", "buy a home", "first home", "home purchase",
                  "home purchases", "ITP", "property transfer tax", "stamp duty", "notary fees"],
     "categories": ["property", "housing", "economy", "taxes"],
     "anchors": ["Property buying cost calculator: ITP, IVA and fees by region",
                 "what buying a home in Spain really costs",
                 "estimate taxes and fees on a home purchase"]},
    {"url": "/calculators/net-salary",
     "keywords": ["minimum wage", "SMI", "salary", "salaries", "wage", "wages", "net pay", "take-home pay",
                  "payslip", "payslips", "IRPF", "income tax", "pay rise", "pay rises", "gross salary"],
     "categories": ["work", "taxes", "economy"],
     "anchors": ["Spain net salary calculator: take-home pay after IRPF",
                 "work out your net salary in Spain",
                 "what a gross salary means after tax"]},
]


def attach_tools(digests, tools=STORY_TOOLS, per_digest=3, amount_pages=None):
    """Attach a 'Calculator' link to stories whose topic a calculator covers.

    Matching works like attach_guides (whole-word keywords, optional
    category filter, most distinct hits wins). Within one edition each
    calculator is linked at most once and at most `per_digest` stories get
    a link, in story order. Others get None.

    With `amount_pages` (see story_amount_pages), a story that quotes a
    euro amount in the right context links to the closest programmatic
    amount page (e.g. /calculators/net-salary-1200-euros-per-month)
    instead of the generic calculator.
    """
    patterns = _keyword_patterns(tools, "keywords", "categories")
    for digest in digests:
        used = set()
        for item in digest.get("stories", []):
            item["tool"] = None
            if len(used) >= per_digest:
                continue
            tool = next((t for t in _best_matches(item, patterns) if t["url"] not in used), None)
            if not tool:
                continue
            used.add(tool["url"])
            text = f"{item.get('title', '')} {item.get('body', '')}"
            amount_link = _amount_page_link(text, (amount_pages or {}).get(tool["url"]))
            if amount_link:
                item["tool"] = {**amount_link, "base": tool["url"]}
                continue
            anchors = tool["anchors"]
            n = int(hashlib.md5(f"{digest.get('date', '')}{tool['url']}".encode()).hexdigest(), 16)
            item["tool"] = {"url": tool["url"], "anchor": anchors[n % len(anchors)]}


# Euro amounts as written in digests: "€1,184", "€ 30,000", "16,576 euros".
# Millions/billions and "k" shorthands are skipped.
_EURO_AMOUNT_RE = re.compile(
    r"(?:€\s?(\d{1,3}(?:,\d{3})+|\d+)(?![\d,])(?:\.\d+)?(?![\d.])(?!\s?(?:bn|billion|million|mn|m\b|k\b))"
    r"|\b(\d{1,3}(?:,\d{3})+|\d+)(?![\d,])(?:\.\d+)?\s?euros?\b)",
    re.I,
)
_SALARY_CTX = r"\b(?:salary|salaries|wage|wages|SMI|earn|earns|earning|earnings|gross|paid|payslip|pay)\b"
_AUTONOMO_CTX = r"\b(?:revenue|turnover|invoic\w*|bill(?:s|ing)?|earn|earns|earning|earnings|income|take[- ]home)\b"
_PROPERTY_CTX = r"\b(?:flat|flats|home|homes|house|houses|property|properties|apartment|apartments|price|prices|costs?)\b"


def story_amount_pages(ns=None, au=None, ry=None):
    """Amount-page groups per calculator URL, for attach_tools.

    Each group: amounts with programmatic pages, the range of quoted
    amounts it accepts, a context regex that must appear near the amount,
    and how to build the URL and anchor text.
    """
    ns = ns or load_net_salary_pages()
    au = au or load_autonomo_pages()
    ry = ry or load_rental_yield_pages()
    calc = "/calculators/"
    return {
        "/calculators/net-salary": [
            {"amounts": ns["monthly"], "range": (600, 8000), "context": _SALARY_CTX,
             "url": lambda a: calc + net_salary_slug("monthly", a),
             "anchor": _amount_anchor("take-home pay on {amount} gross a month")},
            {"amounts": ns["annual"], "range": (9000, 150000), "context": _SALARY_CTX,
             "url": lambda a: calc + net_salary_slug("annual", a),
             "anchor": _amount_anchor("net pay on a {amount} gross salary in Spain")},
        ],
        "/calculators/autonomo-tax": [
            {"amounts": au["monthly"], "range": (800, 6000), "context": _AUTONOMO_CTX,
             "url": lambda a: calc + autonomo_slug("monthly", a),
             "anchor": _amount_anchor("what an autónomo must bill to take home {amount} a month")},
            {"amounts": au["revenue"], "range": (10000, 120000), "context": _AUTONOMO_CTX,
             "url": lambda a: calc + autonomo_slug("revenue", a),
             "anchor": _amount_anchor("autónomo net pay on {amount} a year")},
        ],
        "/calculators/rental-yield": [
            {"amounts": ry["prices"], "range": (90000, 1100000), "context": _PROPERTY_CTX,
             "url": lambda a: calc + rental_yield_slug(a),
             "anchor": _amount_anchor("rental yield on a {amount} property in Spain")},
        ],
    }


def _amount_anchor(key):
    """Amount-page anchor in `lang`: the English text is the STRINGS key."""
    return lambda a, lang="en": tr(lang, key, amount=eur(a, lang))


def _amount_page_link(text, groups, tolerance=0.1, window=70, lang="en"):
    """Link to the amount page closest (within `tolerance`) to the first
    euro amount in `text` that falls in a group's range and has that
    group's context words within `window` characters. None otherwise.
    `lang` only picks the anchor's language (matching reads English text)."""
    if not groups:
        return None
    for m in _EURO_AMOUNT_RE.finditer(text):
        value = int((m.group(1) or m.group(2)).replace(",", ""))
        near = text[max(0, m.start() - window):m.end() + window]
        for g in groups:
            lo, hi = g["range"]
            if not lo <= value <= hi or not re.search(g["context"], near, re.I):
                continue
            best = min(g["amounts"], key=lambda a: abs(a - value))
            if abs(best - value) <= tolerance * value:
                return {"url": g["url"](best), "anchor": g["anchor"](best, lang)}
    return None


def attach_twin_links(lang, digests, en_digests, articles, amount_pages=None):
    """Story lines of translated digests (in `lang`) from their English twin stories.

    Stories pair by a shared source URL (their stable identity across
    languages). 'Calculator:' lines copy the twin's calculator with an anchor
    in `lang`: STORY_TOOLS keywords and the amount regexes read English text.
    Each calculator is linked once per edition, as in attach_tools, also when
    two translated stories share one twin. 'Explainer:' lines keep the keyword
    match on the translated articles (attach_guides) and fall back to the
    twin's guide, with the translated article title. digest.html localizes
    the URLs.
    Run after attach_guides/attach_tools on both languages."""
    by_path = articles_by_path(articles)
    by_date = {d["date"]: d for d in en_digests}
    for digest in digests:
        en = by_date.get(digest["date"]) or {}
        by_source = {s["url"]: item for item in en.get("stories", [])
                     for s in item.get("sources") or [] if s.get("url")}
        used = set()  # calculators already linked in this edition
        for item in digest.get("stories", []):
            twin = next((by_source[s["url"]] for s in item.get("sources") or []
                         if s.get("url") in by_source), None)
            guide = twin and twin.get("guide")
            if not item.get("guide") and guide and guide["url"] in by_path:
                item["guide"] = {"title": by_path[guide["url"]]["title"], "url": guide["url"]}
            tool = twin and twin.get("tool")
            base = tool and (tool.get("base") or tool["url"])
            if not tool or base in used:
                item["tool"] = None
                continue
            used.add(base)
            if tool.get("base"):
                text = f"{twin.get('title', '')} {twin.get('body', '')}"
                link = _amount_page_link(text, (amount_pages or {}).get(tool["base"]), lang=lang)
                item["tool"] = {**link, "base": tool["base"]}
            else:
                item["tool"] = {"url": tool["url"], "anchor": tr(lang, tool["anchor"])}


# Calculator cards for the "Tools and guides" blocks on digests and
# category pages (same copy as the homepage cards).
CALCULATOR_CARDS = {
    "/calculators/net-salary": ("Net Salary Calculator", "Your payslip after IRPF and Social Security, and the Renta refund."),
    "/calculators/autonomo-tax": ("Autónomo Tax Calculator", "Social security quota and IRPF for the self-employed."),
    "/calculators/property-buying-cost": ("Property Buying Cost Calculator", "ITP, IVA/IGIC, AJD, notary and registry fees by region."),
    "/calculators/rental-yield": ("Rental Yield Calculator", "Net yield, cash flow and IRR with resident and non-resident taxes."),
    "/calculators/electricity-bill": ("Electricity Bill Calculator", "PVPC and tariff comparison for your monthly bill."),
}

# Calculators and guides that fit each story category, best first.
CATEGORY_HUBS = {
    "property": ["/calculators/property-buying-cost", "/articles/spain-property-guide", "/calculators/rental-yield"],
    "housing": ["/articles/spain-housing-crisis", "/articles/spain-property-guide", "/calculators/rental-yield"],
    "work": ["/calculators/net-salary", "/calculators/autonomo-tax", "/articles/autonomo-taxes-spain"],
    "taxes": ["/calculators/net-salary", "/calculators/autonomo-tax", "/articles/autonomo-taxes-spain"],
    "economy": ["/calculators/net-salary", "/calculators/electricity-bill", "/articles/switching-electricity-provider-spain"],
    "politics": ["/articles/how-spain-is-governed", "/articles/how-spain-votes"],
    "visa": ["/calculators/autonomo-tax", "/articles/autonomo-taxes-spain", "/calculators/net-salary"],
    "migration": ["/calculators/net-salary", "/calculators/autonomo-tax", "/articles/autonomo-taxes-spain"],
}


def hub_card(url, articles_by_url, lang="en"):
    """Card dict for a calculator or article URL, or None if unknown.

    `kind` stays English (it is also a CSS class); templates translate it."""
    if url in CALCULATOR_CARDS:
        title, desc = CALCULATOR_CARDS[url]
        return {"url": localize(lang, url), "title": tr(lang, title), "desc": tr(lang, desc), "kind": "Calculator"}
    a = articles_by_url.get(url)
    if a:
        return {"url": localize(lang, url), "title": a["title"],
                "desc": tr(lang, "A {n}-minute read", n=a["reading_time"]), "kind": "Guide"}
    return None


def articles_by_path(articles):
    """Articles keyed by English path (/articles/<slug>), as hub_card expects.

    Translated article dicts carry the English path in `path`; their cards get
    the translated title and localize() links the twin."""
    return {a.get("path", a["url"]): a for a in articles}


def category_hub_cards(slug, articles_by_url, lang="en"):
    return [c for c in (hub_card(u, articles_by_url, lang) for u in CATEGORY_HUBS.get(slug, [])) if c]


def article_hub_cards(article, articles_by_url, limit=3, lang="en"):
    """Calculator/guide cards for the end of an article.

    Uses the article's `related` URLs when set, else CATEGORY_HUBS for its
    story_categories in order. The article itself and unknown URLs are skipped.
    `articles_by_url` is keyed by English path (articles_by_path).
    """
    urls = article.get("related") or [u for cat in article.get("story_categories", [])
                                      for u in CATEGORY_HUBS.get(cat, [])]
    cards = []
    for url in dict.fromkeys(urls):
        if url == article.get("path", article["url"]):
            continue
        card = hub_card(url, articles_by_url, lang)
        if card:
            cards.append(card)
        if len(cards) >= limit:
            break
    return cards


def attach_digest_hubs(digests, articles, limit=3, lang="en"):
    """Pick up to `limit` calculator/guide cards for the end of each edition.

    Candidates come from CATEGORY_HUBS for the edition's categories, most
    frequent category first. Pages already linked from a story line
    (guide or tool) are skipped so the block adds new link targets.
    """
    by_url = articles_by_path(articles)
    for digest in digests:
        stories = digest.get("stories", [])
        linked = set()
        for item in stories:
            if item.get("guide"):
                linked.add(item["guide"]["url"])
            if item.get("tool"):
                # Amount pages count as their base calculator.
                linked.add(item["tool"].get("base") or item["tool"]["url"])
        counts = Counter((s.get("category") or "").lower() for s in stories)
        cards = []
        for cat, _ in counts.most_common():
            for url in CATEGORY_HUBS.get(cat, []):
                if len(cards) >= limit:
                    break
                if url in linked or any(c["url"] == localize(lang, url) for c in cards):
                    continue
                card = hub_card(url, by_url, lang)
                if card:
                    cards.append(card)
        digest["hub_cards"] = cards


def share_links(abs_url, text, long_text=None):
    """Build static share URLs (no JS SDKs) for X/TG/WA/FB/Threads + copy link.

    X keeps the short text (280-char limit); Telegram/WhatsApp/Threads get
    long_text when provided (falls back to text). Facebook ``quote``
    carries long_text — FB scrapes OG tags by default, but ``quote``
    sometimes surfaces as pre-filled text for manual posting."""
    u, t = quote(abs_url, safe=""), quote(text, safe="")
    tl = quote(long_text or text, safe="")
    return {
        "url": abs_url,
        "x": f"https://x.com/intent/tweet?text={t}&url={u}",
        "facebook": f"https://www.facebook.com/sharer/sharer.php?u={u}&quote={tl}",
        "telegram": f"https://t.me/share/url?url={u}&text={tl}",
        "whatsapp": f"https://wa.me/?text={tl}%20{u}",
        "threads": f"https://www.threads.com/intent/post?text={tl}&url={u}",
    }


def attach_share(digests):
    """Attach page-level + per-story share links (absolute URLs)."""
    for digest in digests:
        lang = digest.get("lang", "en")
        page_url = f"{SITE_URL}{digest['url']}"
        digest["share"] = share_links(
            page_url, tr(lang, "{headline} — Spain Daily Digest", headline=digest["headline"]))
        for pos, item in enumerate(digest.get("stories", []), start=1):
            abs_url = f"{page_url}#news-{pos}"
            item["share"] = share_links(
                abs_url, tr(lang, "{title} — via Spanified", title=item.get("title", "")))


def digest_podcast_context(ep):
    """Player data for digest.html; None when the day has no episode."""
    if not ep:
        return None
    date = ep["date"]
    duration = int(ep["duration"])
    m, sec = divmod(duration, 60)
    return {
        "audio_url": f"{PODCAST_MEDIA_URL}/episodes/{date}.mp3",
        "title": ep["title"],
        "duration": duration,
        "minutes": max(1, round(duration / 60)),
        "iso_duration": f"PT{m}M{sec}S",
        "chapters": [{"start": round(float(c["startTime"]), 3), "title": c["title"],
                      "label": f"{int(c['startTime']) // 60}:{int(c['startTime']) % 60:02d}"}
                     for c in ep.get("chapters", [])],
    }


def lang_out_dir(lang, *parts):
    """Output directory for a page section: <out>/<parts> or <out>/es/<parts>."""
    return os.path.join(OUT_DIR, *([lang] if lang != "en" else []), *parts)


def register_twins(lang, digests=(), en_categories=None, articles=(), en_articles=()):
    """Add a language's digests, archive pages, categories and articles to TWIN_PATHS.

    Call before rendering: English pages need it for hreflang, translated pages
    for their links. Digests are expected to have an English twin (same date);
    categories and articles only count when English has them too.
    """
    paths = TWIN_PATHS[lang]
    en_article_paths = {a["path"] for a in en_articles}
    article_paths = [a["path"] for a in articles if a["path"] in en_article_paths]
    paths.update(article_paths)
    if article_paths:
        pages = (len(article_paths) + ARTICLES_PAGE_SIZE - 1) // ARTICLES_PAGE_SIZE
        paths.update(articles_url(p) for p in range(1, pages + 1))

    paths.update(f"/archive/{d['date']}" for d in digests)
    if digests:
        total_pages = (len(digests) + PAGE_SIZE - 1) // PAGE_SIZE
        paths.update(archive_url(p) for p in range(1, total_pages + 1))
    cats = set(collect_categories(digests))
    if en_categories is not None:
        cats &= set(en_categories)
    paths.update(f"/category/{slug}" for slug in cats)


def render_digests(env, digests, episodes_by_date=None, lang="en"):
    episodes_by_date = episodes_by_date or {}
    out_dir = ARCHIVE_DIR if lang == "en" else lang_out_dir(lang, "archive")
    os.makedirs(out_dir, exist_ok=True)
    # Clear previously generated HTML inside archive/ so removed digests don't linger.
    for filename in os.listdir(out_dir):
        if filename.endswith(".html"):
            os.remove(os.path.join(out_dir, filename))

    template = env.get_template("digest.html")
    rel_dir = lang_path(lang, "/archive")[1:]
    for i, digest in enumerate(digests):
        crumbs = [
            {"name": tr(lang, "Home"), "url": localize(lang, "/")},
            {"name": tr(lang, "Archive"), "url": localize(lang, "/archive/")},
            {"name": digest["date_display"], "url": digest["url"], "current": True},
        ]
        # digests is newest-first: i-1 is the newer day, i+1 the older day.
        older = digests[i + 1] if i + 1 < len(digests) else None
        newer = digests[i - 1] if i > 0 else None
        day_nav = {
            "older": {"url": older["url"], "date_display": older["date_display"]} if older else None,
            "newer": {"url": newer["url"], "date_display": newer["date_display"]} if newer else None,
        }
        # The podcast is English audio: translated pages leave the player out.
        podcast = digest_podcast_context(episodes_by_date.get(digest["date"])) if lang == "en" else None
        output = template.render(digest=digest, emoji=CATEGORY_EMOJI, crumbs=crumbs, day_nav=day_nav,
                                 podcast=podcast, js_version=js_version(), page_lang=lang,
                                 alt_path=f"/archive/{digest['date']}")
        dest = os.path.join(out_dir, f"{digest['date']}.html")
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"  wrote {rel_dir}/{digest['date']}.html")


def render_archive(env, digests, lang="en"):
    total = len(digests)
    total_pages = max(1, (total + PAGE_SIZE - 1) // PAGE_SIZE) if total else 1
    template = env.get_template("archive.html")
    out_dir = ARCHIVE_DIR if lang == "en" else lang_out_dir(lang, "archive")
    os.makedirs(out_dir, exist_ok=True)
    rel_dir = lang_path(lang, "/archive")[1:]

    for page in range(1, total_pages + 1):
        start = (page - 1) * PAGE_SIZE
        page_digests = digests[start:start + PAGE_SIZE]
        crumbs = [{"name": tr(lang, "Home"), "url": localize(lang, "/")}]
        if page == 1:
            crumbs.append({"name": tr(lang, "Archive"), "url": archive_url(1, lang), "current": True})
        else:
            crumbs.append({"name": tr(lang, "Archive"), "url": archive_url(1, lang)})
            crumbs.append({"name": tr(lang, "Page {n}", n=page), "url": archive_url(page, lang), "current": True})
        output = template.render(digests=page_digests, pagination=pagination(page, total_pages, lang), crumbs=crumbs,
                                 page_lang=lang, canonical_path=archive_url(page, lang),
                                 alt_path=archive_url(page))
        name = "index.html" if page == 1 else f"{page}.html"
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"  wrote {rel_dir}/{name}")


def render_articles_list(env, articles, lang="en"):
    total = len(articles)
    total_pages = max(1, (total + ARTICLES_PAGE_SIZE - 1) // ARTICLES_PAGE_SIZE) if total else 1
    template = env.get_template("articles.html")
    out_dir = ARTICLES_DIR if lang == "en" else lang_out_dir(lang, "articles")
    rel_dir = lang_path(lang, "/articles")[1:]
    os.makedirs(out_dir, exist_ok=True)
    # Clear previously generated listing pages so removed articles don't linger.
    for filename in os.listdir(out_dir):
        dest = os.path.join(out_dir, filename)
        if not os.path.isfile(dest):
            continue
        if filename == "index.html" or (filename[:-5].isdigit() and filename.endswith(".html")):
            os.remove(dest)

    for page in range(1, total_pages + 1):
        start = (page - 1) * ARTICLES_PAGE_SIZE
        page_articles = articles[start:start + ARTICLES_PAGE_SIZE]
        crumbs = [{"name": tr(lang, "Home"), "url": localize(lang, "/")}]
        if page == 1:
            crumbs.append({"name": tr(lang, "Articles"), "url": lang_path(lang, "/articles/"), "current": True})
        else:
            crumbs.append({"name": tr(lang, "Articles"), "url": lang_path(lang, "/articles/")})
            crumbs.append({"name": tr(lang, "Page {n}", n=page), "url": lang_path(lang, f"/articles/{page}"), "current": True})
        output = template.render(articles=page_articles, pagination=articles_pagination(page, total_pages, lang),
                                 crumbs=crumbs, page_lang=lang, canonical_path=lang_path(lang, articles_url(page)),
                                 alt_path=articles_url(page))
        name = "index.html" if page == 1 else f"{page}.html"
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"  wrote {rel_dir}/{name}")


def render_article_pages(env, articles, lang="en"):
    """Render /articles/<slug> (or /es/articles/<slug> from load_articles("es")).

    Translated pages localize every internal link in the body and FAQ."""
    out_dir = ARTICLES_DIR if lang == "en" else lang_out_dir(lang, "articles")
    rel_dir = lang_path(lang, "/articles")[1:]
    os.makedirs(out_dir, exist_ok=True)
    # Clear previously generated article pages (slug files), keep listing files.
    for filename in os.listdir(out_dir):
        dest = os.path.join(out_dir, filename)
        if not os.path.isfile(dest) or not filename.endswith(".html"):
            continue
        if filename == "index.html" or filename[:-5].isdigit():
            continue
        os.remove(dest)

    template = env.get_template("article.html")
    by_path = articles_by_path(articles)
    for article in articles:
        crumbs = [
            {"name": tr(lang, "Home"), "url": localize(lang, "/")},
            {"name": tr(lang, "Articles"), "url": lang_path(lang, "/articles/")},
            {"name": article["title"], "url": article["url"], "current": True},
        ]
        if lang != "en":
            article = dict(article, body_html=localize_links(lang, article["body_html"]),
                           faq=[dict(f, a_html=localize_links(lang, f["a_html"])) for f in article["faq"]])
        output = template.render(article=article, crumbs=crumbs, js_version=js_version(),
                                 hub_cards=article_hub_cards(article, by_path, lang=lang),
                                 page_lang=lang, alt_path=article["path"])
        dest = os.path.join(out_dir, f"{article['slug']}.html")
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"  wrote {rel_dir}/{article['slug']}.html")


def collect_categories(digests):
    """Group all stories by category slug (newest digest first)."""
    cats = {}
    for digest in digests:
        for item in digest.get("stories", []):
            slug = (item.get("category") or "news").lower()
            cats.setdefault(slug, []).append({**item, "date": digest["date"], "date_display": digest["date_display"]})
    return cats


def render_categories(env, digests, articles=(), lang="en"):
    """Render /category/<slug> (or /es/category/<slug>); returns the slugs.

    Translated categories are rendered only when registered in TWIN_PATHS (an
    English twin exists)."""
    cats = collect_categories(digests)
    cats = {slug: v for slug, v in cats.items() if has_twin(lang, f"/category/{slug}")}
    articles_by_url = articles_by_path(articles)
    cat_dir = lang_out_dir(lang, "category")
    os.makedirs(cat_dir, exist_ok=True)
    # Clear previously generated pages so removed categories don't linger.
    for filename in os.listdir(cat_dir):
        if filename.endswith(".html"):
            os.remove(os.path.join(cat_dir, filename))

    template = env.get_template("category.html")
    meta = lang_copy(lang, "CATEGORY_META", CATEGORY_META)
    descriptions = lang_copy(lang, "CATEGORY_DESCRIPTIONS", CATEGORY_DESCRIPTIONS)
    h1s = getattr(LANGS[lang].copy, "CATEGORY_H1", {})  # optional: a longer H1 than the menu name
    rel_dir = lang_path(lang, "/category")[1:]
    for slug, stories in sorted(cats.items()):
        name = category_name(slug, lang)
        path = f"/category/{slug}"
        crumbs = [
            {"name": tr(lang, "Home"), "url": localize(lang, "/")},
            {"name": name, "url": lang_path(lang, path), "current": True},
        ]
        meta_title, meta_desc = meta.get(slug, (tr(lang, "{name} News in Spain, in English — Spanified", name=name), ""))
        output = template.render(
            category_name=name,
            category_inline=(tr(lang, CATEGORY_INLINE[slug]) if slug in CATEGORY_INLINE
                             else LANGS[lang].mid_sentence(name)),
            category_h1=h1s.get(slug, name),
            slug=slug,
            emoji=CATEGORY_EMOJI.get(slug, "\U0001F4F0"),
            category_description=descriptions.get(slug, ""),
            meta_title=meta_title,
            meta_description=meta_desc,
            stories=stories,
            hub_cards=category_hub_cards(slug, articles_by_url, lang),
            crumbs=crumbs,
            page_lang=lang,
            canonical_path=lang_path(lang, path),
            alt_path=path,
        )
        dest = os.path.join(cat_dir, f"{slug}.html")
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"  wrote {rel_dir}/{slug}.html ({len(stories)} stories)")
    return sorted(cats.keys())



# Source files (git pathspecs, repo-relative) behind each calculator page.
# Their newest commit date becomes the page's sitemap lastmod.
CALC_SOURCES = {
    "net-salary": ["templates/calculator-net-salary.html", "static/js/net-salary*.js", "data/videos.json"],
    "autonomo-tax": ["templates/calculator-autonomo.html", "static/js/autonomo*.js", "data/videos.json"],
    "property-buying-cost": ["templates/calculator-property-buying-cost.html", "static/js/property-buying-cost*.js"],
    "rental-yield": ["templates/calculator-rental-yield.html", "static/js/rental-yield*.js"],
    "electricity-bill": ["templates/calculator-electricity.html", "static/js/electricity*.js"],
}
# Amount pages also depend on their own template, page list and grid script.
CALC_AMOUNT_SOURCES = {
    "net-salary": ["templates/calculator-net-salary-amount.html", "data/net-salary-pages.json",
                   "scripts/net-salary-grid.mjs", "data/videos.json"],
    "autonomo-tax": ["templates/calculator-autonomo-amount.html", "data/autonomo-pages.json",
                     "scripts/autonomo-grid.mjs", "data/videos.json"],
    "rental-yield": ["templates/calculator-rental-yield-amount.html", "data/rental-yield-pages.json",
                     "scripts/rental-yield-grid.mjs"],
}

_git_lastmod_cache = {}


def git_lastmod(*pathspecs):
    """Date (YYYY-MM-DD) of the newest commit touching any of the pathspecs, or None
    when git or history is unavailable. CI must check out full history (fetch-depth: 0)."""
    import subprocess

    key = tuple(pathspecs)
    if key not in _git_lastmod_cache:
        try:
            res = subprocess.run(
                ["git", "log", "-1", "--format=%cs", "--", *pathspecs],
                check=True, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", cwd=SCRIPT_DIR,
            )
            _git_lastmod_cache[key] = res.stdout.strip() or None
        except (OSError, subprocess.CalledProcessError):
            _git_lastmod_cache[key] = None
    return _git_lastmod_cache[key]


def article_lastmod(article):
    """Newest of the article's publication date and its source file's last commit."""
    dates = [d for d in (article.get("date"), article.get("updated"), article.get("src_path") and git_lastmod(article["src_path"])) if d]
    return max(dates) if dates else None


def calc_lastmod(calc, amount_page=False, lang="en"):
    paths = CALC_SOURCES[calc] + (CALC_AMOUNT_SOURCES[calc] if amount_page else [])
    # A language's long copy, when it is not in the shared template, counts for that language only.
    copies = [path.replace("templates/", f"templates/calc-copy/{lang}/", 1) for path in paths if path.startswith("templates/")]
    paths = paths + [path for path in copies if os.path.isfile(os.path.join(SCRIPT_DIR, path))]
    return git_lastmod(*paths)


def split_lang_path(path):
    """'/es/archive/' -> ('es', '/archive/'); English paths come back as they are."""
    for lang in TWIN_LANGS:
        if path.startswith(f"/{lang}/"):
            return lang, path[len(lang) + 1:]
    return "en", path


def sitemap_hreflang(url):
    """xhtml:link alternates of a page (any language): the same links, x-default
    included, as partials/hreflang.html puts in the <head> of every version."""
    links = [(language.code, href) for language, href in alternates(*split_lang_path(url[len(SITE_URL):]))]
    links += [("x-default", href) for _, href in links[:1]]
    return "".join(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{href}"/>' for lang, href in links)


def digest_sitemap_urls(digests, lang="en"):
    """(url, lastmod) for the archive listing pages and every digest."""
    latest = digests[0]["date"] if digests else None
    total = len(digests)
    total_pages = (total + PAGE_SIZE - 1) // PAGE_SIZE if total else 1
    urls = [(SITE_URL + archive_url(1, lang), latest)]
    for page in range(2, total_pages + 1):
        page_digests = digests[(page - 1) * PAGE_SIZE:page * PAGE_SIZE]
        urls.append((SITE_URL + archive_url(page, lang), page_digests[0]["date"] if page_digests else None))
    for digest in digests:
        urls.append((SITE_URL + lang_path(lang, f"/archive/{digest['date']}"), digest["date"]))
    return urls


def article_sitemap_urls(articles, lang="en"):
    """(url, lastmod) for the articles listing (page 1 plus extra pages) and every article."""
    if lang != "en" and not articles:
        return []
    total = len(articles)
    total_pages = (total + ARTICLES_PAGE_SIZE - 1) // ARTICLES_PAGE_SIZE if total else 1
    urls = [(SITE_URL + lang_path(lang, "/articles/"), articles[0]["date"] if articles else None)]
    for page in range(2, total_pages + 1):
        urls.append((SITE_URL + lang_path(lang, f"/articles/{page}"), None))
    for article in articles:
        urls.append((SITE_URL + article["url"], article_lastmod(article)))
    return urls


def category_lastmods(digests):
    """{category slug: date of its newest story}."""
    return {slug: stories[0]["date"] for slug, stories in collect_categories(digests).items()}


def render_sitemap(digests, categories=(), articles=(), salary_pages=(), autonomo_pages=(), rental_yield_pages=(),
                   category_lastmod=None, twins=None):
    """sitemap.xml: every indexable page in every language. `twins` is
    {lang: {"digests": [...], "articles": [...]}} for the translations."""
    # lastmod only where it is real: the newest digest drives the home page,
    # archive and category pages; articles and calculators use the last git
    # commit of their sources. Static pages get none rather than a misleading
    # build date.
    latest = digests[0]["date"] if digests else None
    category_lastmod = category_lastmod or {}
    urls = [(SITE_URL + "/", latest)] + [
        (SITE_URL + "/" + name[:-len(".html")], None)
        for name in STATIC_PAGES
        if name.endswith(".html") and name != "index.html" and name not in NOINDEX_PAGES
    ]
    # Archive listing (page 1) plus extra pages, then every digest.
    urls.extend(digest_sitemap_urls(digests))
    urls.extend(article_sitemap_urls(articles))
    for slug in categories:
        urls.append((SITE_URL + f"/category/{slug}", category_lastmod.get(slug)))
    def calc_urls(lang):
        found = [("/calculators/" + calc, calc_lastmod(calc, lang=lang)) for calc in CALC_SOURCES]
        for calc, paths in (("net-salary", salary_pages), ("autonomo-tax", autonomo_pages), ("rental-yield", rental_yield_pages)):
            found += [(path, calc_lastmod(calc, amount_page=True, lang=lang)) for path in paths]
        return found

    urls.extend((SITE_URL + path, lastmod) for path, lastmod in calc_urls("en"))
    # Only the canonical quiz landing page is indexable (quiz.html ships
    # index,follow). The -success / -subscribed / -result-* variants stay
    # noindex,nofollow and must never enter the sitemap.
    urls.append((SITE_URL + "/quiz/ai-or-real", None))
    urls.append((SITE_URL + "/quiz/spanish-law-or-myth", None))
    # Translations: whatever is built and indexable in each language.
    for lang in TWIN_LANGS:
        twin = (twins or {}).get(lang) or {"digests": (), "articles": ()}
        lang_urls = [("/", twin["digests"][0]["date"] if twin["digests"] else None)]
        lang_urls += [("/" + name[:-len(".html")], None) for name in lang_pages(lang)]
        lang_urls += [(split_lang_path(url[len(SITE_URL):])[1], lastmod) for url, lastmod in
                      digest_sitemap_urls(twin["digests"], lang) + article_sitemap_urls(twin["articles"], lang)]
        lang_urls += [(f"/category/{slug}", lastmod)
                      for slug, lastmod in sorted(category_lastmods(twin["digests"]).items())]
        lang_urls += calc_urls(lang) + [(path, None) for path in quiz_paths(lang)]
        urls.extend((SITE_URL + lang_path(lang, path), lastmod) for path, lastmod in lang_urls if indexable(lang, path))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>']
    lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                 'xmlns:xhtml="http://www.w3.org/1999/xhtml">')
    for url, lastmod in urls:
        tag = f"<loc>{url}</loc>"
        if lastmod:
            tag += f"<lastmod>{lastmod}</lastmod>"
        tag += sitemap_hreflang(url)
        lines.append(f"  <url>{tag}</url>")
    lines.append("</urlset>")

    dest = os.path.join(OUT_DIR, "sitemap.xml")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"  wrote sitemap.xml ({len(urls)} urls)")


PODCAST_SRC_DIR = os.path.join(SCRIPT_DIR, "data", "podcast")
# MP3s live in Cloudflare R2 (bucket spanified-podcast), never in git.
PODCAST_MEDIA_URL = "https://media.spanified.com"
PODCAST_TITLE = "Spain Daily — Daily News Digest from Spain in English"
PODCAST_SUMMARY = (
    "Spain news in English, every day in a few minutes. A daily briefing for "
    "English speakers in Spain: immigrants and residents, Spaniards who "
    "follow the news in English, and foreigners with a holiday home here. "
    "New laws, taxes, housing and rent, visas and residency, NIE and "
    "paperwork, work, prices and travel, and what each change means for you."
)
PODCAST_OWNER_EMAIL = "support@spanified.com"
# Podcasting 2.0 GUID: uuidv5(podcast namespace, "spanified.com/podcast.xml").
# Must never change once the feed is submitted.
PODCAST_GUID = "b96af1a0-4554-50df-9ac5-f4542bce76ee"


def load_podcast_episodes():
    """data/podcast/YYYY-MM-DD.json, newest first (written by podcast_publish.py)."""
    if not os.path.isdir(PODCAST_SRC_DIR):
        return []
    episodes = []
    for name in sorted(os.listdir(PODCAST_SRC_DIR), reverse=True):
        if re.match(r"^\d{4}-\d{2}-\d{2}\.json$", name):
            with open(os.path.join(PODCAST_SRC_DIR, name), encoding="utf-8") as fh:
                episodes.append(json.load(fh))
    return episodes


def _rfc2822(date_str):
    dt = datetime.strptime(date_str, "%Y-%m-%d").replace(
        hour=8, tzinfo=ZoneInfo("Europe/Madrid"))
    return format_datetime(dt)


def _hms(seconds):
    seconds = int(seconds)
    return f"{seconds // 3600:02d}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}"


# YouTube cuts longer episode titles, losing the date.
PODCAST_TITLE_MAX = 100


def podcast_episode_title(episode, number):
    """"#<n> <title> | Spain Daily News | <d Mon YYYY>"; any leading date in the stored title is dropped.

    Over PODCAST_TITLE_MAX: "Spain News", then no year, then the title is cut."""
    title = re.sub(r"^\d{4}-\d{2}-\d{2}\s*[:\-–—]\s*", "", episode["title"]).strip()
    dt = datetime.strptime(episode["date"], "%Y-%m-%d")
    prefix, day = f"#{number} ", f"{dt.day} {dt:%b}"
    for suffix in (f" | Spain Daily News | {day} {dt.year}",
                   f" | Spain News | {day} {dt.year}",
                   f" | Spain News | {day}"):
        room = PODCAST_TITLE_MAX - len(prefix) - len(suffix)
        if len(title) <= room:
            return f"{prefix}{title}{suffix}"
    title = title[:room].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
    return f"{prefix}{title}{suffix}"


PODCAST_SUPPORT_URL = "https://buymeacoffee.com/spanified"


def podcast_episode_notes(episode, digest_dates=()):
    lines = []
    summary = (episode.get("summary") or "").strip()
    # The support line always goes last, so drop any copy the pipeline put in the summary.
    summary = "\n".join(l for l in summary.splitlines() if PODCAST_SUPPORT_URL not in l).strip()
    if summary:
        lines += [f"🇪🇸 {summary}", ""]
    if episode.get("chapters"):
        lines.append("⏱️ In this episode:")
        for ch in episode["chapters"]:
            lines.append(f"{_hms(ch['startTime'])} {ch['title']}")
        lines.append("")
    if episode["date"] in digest_dates:
        lines.append(f"📰 Read the full digest: {SITE_URL}/archive/{episode['date']}")
    lines.append(f"📬 Subscribe to the newsletter: {SITE_URL}/subscribe")
    lines += ["", f"☕ Enjoying Spain Daily? Support us: {PODCAST_SUPPORT_URL}"]
    return "\n".join(lines)


def _transcript_srt(segments):
    """Podcasting 2.0 JSON transcript segments -> SRT text."""
    def ts(t):
        ms = int(round(float(t) * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    blocks = []
    for i, seg in enumerate(segments, 1):
        text = seg["body"].strip()
        if seg.get("speaker"):
            text = f"{seg['speaker']}: {text}"
        blocks.append(f"{i}\n{ts(seg['startTime'])} --> {ts(seg['endTime'])}\n{text}\n")
    return "\n".join(blocks)


def render_podcast_feed(episodes, digest_dates=()):
    """podcast.xml (RSS 2.0 + itunes + podcast namespaces) and
    podcast/chapters/<date>.json for Apple / Spotify / YouTube."""
    esc = lambda s: html.escape(str(s), quote=True)
    cover = f"{SITE_URL}/static/podcast-cover.jpg"
    feed_url = f"{SITE_URL}/podcast.xml"
    chapters_dir = os.path.join(OUT_DIR, "podcast", "chapters")
    os.makedirs(chapters_dir, exist_ok=True)
    transcripts_dir = os.path.join(OUT_DIR, "podcast", "transcripts")
    os.makedirs(transcripts_dir, exist_ok=True)

    out = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"'
        ' xmlns:podcast="https://podcastindex.org/namespace/1.0"'
        ' xmlns:atom="http://www.w3.org/2005/Atom"'
        ' xmlns:content="http://purl.org/rss/1.0/modules/content/">',
        "<channel>",
        f"  <title>{esc(PODCAST_TITLE)}</title>",
        f"  <link>{SITE_URL}/</link>",
        f'  <atom:link href="{feed_url}" rel="self" type="application/rss+xml"/>',
        "  <language>en</language>",
        f"  <description>{esc(PODCAST_SUMMARY)}</description>",
        f"  <copyright>© {datetime.now().year} Spanified</copyright>",
        "  <itunes:author>Spanified</itunes:author>",
        "  <itunes:owner>",
        "    <itunes:name>Spanified</itunes:name>",
        f"    <itunes:email>{PODCAST_OWNER_EMAIL}</itunes:email>",
        "  </itunes:owner>",
        f'  <itunes:image href="{cover}"/>',
        f"  <image><url>{cover}</url><title>{esc(PODCAST_TITLE)}</title><link>{SITE_URL}/</link></image>",
        '  <itunes:category text="News"><itunes:category text="Daily News"/></itunes:category>',
        "  <itunes:explicit>false</itunes:explicit>",
        "  <itunes:type>episodic</itunes:type>",
        f'  <podcast:locked owner="{PODCAST_OWNER_EMAIL}">yes</podcast:locked>',
        f"  <podcast:guid>{PODCAST_GUID}</podcast:guid>",
    ]
    valid = [e for e in episodes if re.match(r"^\d{4}-\d{2}-\d{2}$", e["date"])]
    numbers = {e["date"]: n for n, e in enumerate(sorted(valid, key=lambda e: e["date"]), 1)}
    for ep in episodes:
        date = ep["date"]
        if date not in numbers:
            continue
        notes = podcast_episode_notes(ep, digest_dates)
        audio = f"{PODCAST_MEDIA_URL}/episodes/{date}.mp3"
        link = f"{SITE_URL}/archive/{date}" if date in digest_dates else f"{SITE_URL}/"
        out += [
            "  <item>",
            f"    <title>{esc(podcast_episode_title(ep, numbers[date]))}</title>",
            f"    <itunes:episode>{numbers[date]}</itunes:episode>",
            f'    <guid isPermaLink="false">spanified-podcast-{date}</guid>',
            f"    <link>{link}</link>",
            f"    <pubDate>{_rfc2822(date)}</pubDate>",
            f"    <description>{esc(notes)}</description>",
            f"    <itunes:summary>{esc(notes)}</itunes:summary>",
            f"    <content:encoded>{esc('<p>' + notes.replace(chr(10), '<br>') + '</p>')}</content:encoded>",
            f'    <enclosure url="{audio}" length="{int(ep["length"])}" type="audio/mpeg"/>',
            f"    <itunes:duration>{int(ep['duration'])}</itunes:duration>",
            "    <itunes:author>Spanified</itunes:author>",
            "    <itunes:episodeType>full</itunes:episodeType>",
            "    <itunes:explicit>false</itunes:explicit>",
        ]
        if ep.get("chapters"):
            with open(os.path.join(chapters_dir, f"{date}.json"), "w", encoding="utf-8") as fh:
                json.dump({"version": "1.2.0", "chapters": ep["chapters"]}, fh, ensure_ascii=False)
            out.append(f'    <podcast:chapters url="{SITE_URL}/podcast/chapters/{date}.json"'
                       ' type="application/json+chapters"/>')
        segments = (ep.get("transcript") or {}).get("segments")
        if segments:
            base = f"{SITE_URL}/podcast/transcripts/{date}"
            with open(os.path.join(transcripts_dir, f"{date}.json"), "w", encoding="utf-8") as fh:
                json.dump(ep["transcript"], fh, ensure_ascii=False)
            with open(os.path.join(transcripts_dir, f"{date}.srt"), "w", encoding="utf-8") as fh:
                fh.write(_transcript_srt(segments))
            out += [
                f'    <podcast:transcript url="{base}.srt" type="application/x-subrip" language="en" rel="captions"/>',
                f'    <podcast:transcript url="{base}.json" type="application/json" language="en"/>',
            ]
        out.append("  </item>")
    out += ["</channel>", "</rss>"]

    with open(os.path.join(OUT_DIR, "podcast.xml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(f"  wrote podcast.xml ({len(episodes)} episode(s))")


def parse_args():
    parser = argparse.ArgumentParser(description="Build the Spanified static site.")
    parser.add_argument(
        "--out",
        default=SCRIPT_DIR,
        help="Output directory (default: repo root, for local preview). "
        "CI uses --out dist.",
    )
    parser.add_argument(
        "--listmonk",
        default=os.environ.get("LISTMONK_URL", "prod"),
        help="Listmonk backend for the subscribe form: 'prod' (default, "
        "https://newsletter.spanified.com), 'local' (dev instance, "
        "https://listmonk.dslab.fyi), or a custom base URL. "
        "Env LISTMONK_URL overrides the default.",
    )
    parser.add_argument(
        "--list-uuid",
        default=os.environ.get("LISTMONK_LIST_UUID"),
        help="Listmonk list UUID for the subscribe form (default: prod "
        "Spain Daily list, or the dev list with --listmonk local). "
        "Env LISTMONK_LIST_UUID overrides.",
    )
    for lang in TWIN_LANGS:
        name = LANGS[lang].english_name
        parser.add_argument(
            f"--{lang}-list-uuid",
            default=os.environ.get(f"LISTMONK_{lang.upper()}_LIST_UUID"),
            help=f"Listmonk list UUID for {name} (lang={lang}) subscribe forms "
            f"(default: prod {name} list, or the dev {name} list with "
            f"--listmonk local). Env LISTMONK_{lang.upper()}_LIST_UUID overrides.",
        )
    parser.add_argument(
        "--analytics",
        choices=("on", "off", "auto"),
        default=_env_analytics(),
        help="Bake GA4 + Meta Pixel into the pages: 'auto' (default) = "
        "enabled only when --out is outside the repo root (CI builds to "
        "dist/), a local build into the repo root gets no analytics; "
        "'on'/'off' force it. Env ANALYTICS overrides the default.",
    )
    return parser.parse_args()


def _env_analytics():
    """Default for --analytics from env ANALYTICS (on/off/auto)."""
    value = (os.environ.get("ANALYTICS") or "auto").strip().lower()
    if value not in ("on", "off", "auto"):
        print(
            f"WARN: ignoring invalid ANALYTICS={value!r} (expected on/off/auto), "
            "using 'auto'",
            file=sys.stderr,
        )
        return "auto"
    return value


def analytics_enabled(args):
    """Whether GA4/Meta Pixel snippets are baked into the rendered pages.

    Explicit --analytics on/off wins; 'auto' enables analytics only for
    builds that output outside the repo root (CI: --out dist) so local
    builds into the repo root never ship tracking code."""
    if args.analytics != "auto":
        return args.analytics == "on"
    return os.path.abspath(args.out) != os.path.abspath(SCRIPT_DIR)


def listmonk_form_action(listmonk):
    """Resolve the --listmonk value to the Listmonk public API route."""
    base = {"prod": LISTMONK_PROD_URL, "local": LISTMONK_LOCAL_URL}.get(
        listmonk, listmonk)
    return base.rstrip("/") + "/api/public/subscription"


def listmonk_list_uuid(args, lang="en"):
    """List UUID of a language's forms: --list-uuid / --<lang>-list-uuid wins,
    otherwise the language's own list per mode. Empty when that list does not
    exist yet, never another language's."""
    override = getattr(args, "list_uuid" if lang == "en" else f"{lang}_list_uuid")
    if override:
        return override
    prod, local = LANGS[lang].list_uuids
    return local if args.listmonk == "local" else prod


def copy_static(out_dir):
    for name in STATIC_COPY:
        src = os.path.join(SCRIPT_DIR, name)
        if not os.path.exists(src):
            print(f"WARN: static asset missing, skipping: {name}", file=sys.stderr)
            continue
        dest = os.path.join(out_dir, name)
        if os.path.exists(dest) and os.path.samefile(src, dest):
            print(f"  kept {name} (build in place)")
            continue
        if os.path.isdir(src):
            shutil.copytree(src, dest, dirs_exist_ok=True)
        else:
            os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
            shutil.copy2(src, dest)
        print(f"  copied {name}")


def pub_date(date_str):
    """Full ISO 8601 with Europe/Madrid offset for schema.org datetimes.

    The digest goes out in the morning; DST offset resolves itself
    (+02:00 summer, +01:00 winter). Falls back to the raw string."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").replace(
            hour=8, tzinfo=ZoneInfo("Europe/Madrid")
        ).isoformat()
    except (ValueError, TypeError):
        return date_str


def css_version():
    """Short content hash of main.css for cache-busting (?v=...)."""
    path = os.path.join(SCRIPT_DIR, "static", "css", "main.css")
    try:
        with open(path, "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return "dev"


def js_importmap():
    """Import map giving every static/js module a ?v=<content hash> URL.

    Entry scripts carry ?v={{ js_version }}, but the modules they import
    (`import './autonomo-calc.js'`) do not, so a browser could keep a stale
    module after a deploy. The map rewrites those nested imports per file."""
    js_dir = os.path.join(SCRIPT_DIR, "static", "js")
    imports = {}
    for name in sorted(os.listdir(js_dir)):
        if not name.endswith(".js"):
            continue
        with open(os.path.join(js_dir, name), "rb") as fh:
            digest = hashlib.md5(fh.read()).hexdigest()[:8]
        imports[f"/static/js/{name}"] = f"/static/js/{name}?v={digest}"
    return json.dumps({"imports": imports}, separators=(",", ":"))


def js_version():
    """Short content hash of calculator JS bundle for cache-busting."""
    h = hashlib.md5()
    for name in ("analytics.js",
                   "autonomo.js", "autonomo-calc.js", "autonomo-form.js",
                   "property-buying-cost.js", "property-buying-cost-calc.js",
                   "property-buying-cost-form.js",
                   "rental-yield.js", "rental-yield-calc.js", "rental-yield-form.js",
                   "net-salary.js", "net-salary-calc.js", "net-salary-form.js", "net-salary-data.js",
                   "net-salary-foral.js",
                   "quiz.js",
                   "quiz-logic.js", "subscribe-form.js", "subscription-store.js",
                   "confirm.js", "webmail.js",
                   "electricity.js", "electricity-calc.js", "electricity-form.js",
                   "video-embed.js", "cookie-consent.js", "cookie-consent-logic.js",
                   "election-explorer.js", "election-filter.js", "election-compare.js",
                   "calc-i18n.js", "tooltips.js",
                   *(f"{calc}-{lang}.js" for lang in TWIN_LANGS for calc in (
                       "net-salary", "autonomo", "property-buying-cost", "rental-yield", "electricity"))):
        path = os.path.join(SCRIPT_DIR, "static", "js", name)
        try:
            with open(path, "rb") as fh:
                h.update(fh.read())
        except OSError:
            pass
    return h.hexdigest()[:8] or "dev"


def load_twins(lang, digests, articles):
    """A language's digests and articles, limited to the dates and slugs
    English has too."""
    en_slugs = {a["slug"] for a in articles}
    # Meta titles follow the English twin: subject-led only where English has a subject.
    has_subject = {d["date"]: bool(d["subject"]) for d in digests}
    return {
        "digests": dedupe_digest_titles([digest_context(d, lang, has_subject[d["date"]])
                                         for d in load_digests(lang) if d["date"] in has_subject]),
        "articles": [a for a in load_articles(lang) if a["slug"] in en_slugs],
    }


def warn_missing_digests(digests, twins):
    """List the English editions without a translation. A warning only: a late
    translation must not block the deploy."""
    for lang, twin in twins.items():
        missing = sorted({d["date"] for d in digests} - {d["date"] for d in twin["digests"]})
        if missing:
            print(f"WARN: {len(missing)} digest(s) have no {LANGS[lang].english_name} translation in "
                  f"data/digests_{lang}: " + ", ".join(missing), file=sys.stderr)


def main():
    args = parse_args()
    out_dir = os.path.abspath(args.out)
    archive_dir = os.path.join(out_dir, "archive")
    os.makedirs(archive_dir, exist_ok=True)

    # Rebind module-level outputs when building into a custom dir.
    global OUT_DIR, ARCHIVE_DIR, ARTICLES_DIR
    OUT_DIR = out_dir
    ARCHIVE_DIR = archive_dir
    ARTICLES_DIR = os.path.join(out_dir, "articles")

    env = Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        autoescape=True,
    )
    register_i18n(env)
    env.globals["current_year"] = datetime.now().year
    env.globals["asset_version"] = css_version()
    # Default for templates not handed js_version explicitly (the cookie
    # banner included by base.html is on every page).
    env.globals["js_version"] = js_version()
    env.globals["js_importmap"] = js_importmap()
    env.globals["site_url"] = SITE_URL
    env.globals["listmonk_form_action"] = listmonk_form_action(args.listmonk)
    env.globals["listmonk_list_uuids"] = {lang: listmonk_list_uuid(args, lang) for lang in LANGS}
    for lang, uuid in env.globals["listmonk_list_uuids"].items():
        if not uuid:
            print(f"WARN: NO LISTMONK LIST for {LANGS[lang].english_name} subscribe forms "
                  f"(--listmonk {args.listmonk}): they render with an empty list and cannot subscribe anyone. "
                  f"Set the list UUID in build.py or pass --{lang}-list-uuid.", file=sys.stderr)
    # Captcha (Cloudflare Turnstile via Worker) only exists in front of the
    # prod API. Local builds post straight at the dev Listmonk — no Worker,
    # so no widget is rendered and the JS token check is skipped.
    env.globals["turnstile_enabled"] = args.listmonk != "local"
    # Analytics (GA4 + Meta Pixel) are consent-gated: base.html only queues
    # gtag() calls and static/js/cookie-consent.js loads the vendor scripts
    # after opt-in. Local builds into the repo root stay tracking-free (see
    # analytics_enabled()) and load nothing even after "Accept".
    # The same value is exposed to every template as a JS global —
    # window.SPANIFIED_ANALYTICS in templates/base.html — because
    # static/js/*.js are copied verbatim (STATIC_COPY) and never rendered.
    env.globals["analytics_enabled"] = analytics_enabled(args)
    env.globals["pub_date"] = pub_date
    env.globals["video_embed"] = video_embed
    # Organization sameAs: every account of the brand, all editions.
    env.globals["site_socials"] = [url for accounts in SOCIALS.values() for url in accounts.values()]

    digests = dedupe_digest_titles([digest_context(d) for d in load_digests()])
    articles = load_articles()
    amount_pages = story_amount_pages()
    attach_guides(digests, articles)
    attach_tools(digests, amount_pages=amount_pages)
    attach_digest_hubs(digests, articles)
    en_categories = collect_categories(digests)
    twins = {lang: load_twins(lang, digests, articles) for lang in TWIN_LANGS}
    warn_missing_digests(digests, twins)
    for lang, twin in twins.items():
        register_twins(lang, twin["digests"], en_categories, twin["articles"], articles)
        TWIN_PATHS[lang].update(calculator_paths() + quiz_paths(lang) + quiz_flow_paths(lang))
        # Guide lines match the translated articles' story_keywords (else the
        # English twin story's guide); calculator lines copy the twin's
        # calculator with translated anchors.
        attach_guides(twin["digests"], twin["articles"])
        attach_twin_links(lang, twin["digests"], digests, twin["articles"], amount_pages)
        attach_digest_hubs(twin["digests"], twin["articles"], lang=lang)
    episodes = load_podcast_episodes()

    print("Copying static assets...")
    copy_static(out_dir)

    print("Building static pages...")
    render_static(env, digests, twins)

    print(f"Building {len(digests)} digest page(s)...")
    attach_related(digests)
    attach_share(digests)
    render_digests(env, digests, {ep["date"]: ep for ep in episodes})

    print("Rendering OG images...")
    from og_images import render_og_images
    render_og_images(digests, articles, out_dir)

    print("Building archive listing...")
    render_archive(env, digests)

    print("Building articles...")
    render_articles_list(env, articles)
    render_article_pages(env, articles)

    print("Building category pages...")
    categories = render_categories(env, digests, articles)

    for lang, twin in twins.items():
        name = LANGS[lang].english_name
        print(f"Building {len(twin['digests'])} {name} digest and {len(twin['articles'])} article page(s)...")
        attach_related(twin["digests"])
        attach_share(twin["digests"])
        render_digests(env, twin["digests"], lang=lang)
        render_og_images(twin["digests"], twin["articles"], out_dir, LANGS[lang].dir, og_text(lang),
                         LANGS[lang].mid_sentence)
        if has_twin(lang, "/archive/"):
            render_archive(env, twin["digests"], lang=lang)
        if has_twin(lang, "/articles/"):
            render_articles_list(env, twin["articles"], lang=lang)
            render_article_pages(env, twin["articles"], lang=lang)
        render_categories(env, twin["digests"], twin["articles"], lang=lang)

    print("Building net salary amount pages...")
    salary_pages = render_net_salary_pages(env)

    print("Building autónomo amount pages...")
    autonomo_pages = render_autonomo_pages(env)

    print("Building rental yield amount pages...")
    rental_yield_pages = render_rental_yield_pages(env)

    print("Building sitemap...")
    render_sitemap(digests, categories, articles, salary_pages, autonomo_pages, rental_yield_pages,
                   category_lastmods(digests), twins)

    print("Writing llms.txt...")
    render_llms_txt(digests, articles, salary_pages, autonomo_pages, rental_yield_pages)

    print("Building podcast feed...")
    render_podcast_feed(episodes, {d["date"] for d in digests})

    for lang, keys in _untranslated.items():
        if keys:
            print(f"WARN: {len(keys)} text(s) have no {LANGS[lang].english_name} in lang_{lang}.py: "
                  + "; ".join(sorted(keys)), file=sys.stderr)
    print("Done.")


if __name__ == "__main__":
    main()
