"""Rules every translation (/<lang>/) follows, checked over a full build for each
language in build.LANGS: html lang and og:locale, canonicals, hreflang and
sitemap for indexable pages, noindex pages that nobody names as an alternate,
no English media where the language opts out, and complete overlay files."""
import json
import re
from html import unescape
from pathlib import Path

import pytest

import build

SITE = build.SITE_URL
by_lang = pytest.mark.parametrize("lang", build.TWIN_LANGS)


def url_of(dist, f):
    rel = f.relative_to(dist).as_posix()
    return f"{SITE}/{rel.removesuffix('index.html') if rel.endswith('index.html') else rel.removesuffix('.html')}"


def head(html):
    return html.split("</head>", 1)[0]


def meta(html, key):
    return [unescape(v) for v in re.findall(rf'<meta (?:name|property)="{re.escape(key)}" content="([^"]*)"', head(html))]


def hreflang(html):
    return dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', head(html)))


def switcher(html):
    nav = re.search(r'<nav\b[^>]*lang-switch.*?</nav>', html, re.S).group(0)
    return set(re.findall(r'<a\b[^>]*\shref="([^"]+)"', nav))


@pytest.fixture(scope="module")
def pages(dist):
    """{lang: {url: html}} of the whole site."""
    out = {lang: {} for lang in build.LANGS}
    for f in sorted(dist.rglob("*.html")):
        url = url_of(dist, f)
        out[build.split_lang_path(url[len(SITE):])[0]][url] = f.read_text(encoding="utf-8")
    return out


@pytest.fixture(scope="module")
def sitemap(dist):
    xml = (dist / "sitemap.xml").read_text(encoding="utf-8")
    return {re.search(r"<loc>(.*?)</loc>", b).group(1): dict(re.findall(r'hreflang="([^"]+)" href="([^"]+)"', b))
            for b in re.findall(r"<url>(.*?)</url>", xml, re.S)}


def english_path(url):
    return build.split_lang_path(url[len(SITE):])[1]


def kept_out(lang, url):
    """Whether the language's own setting keeps this page out of the index."""
    return english_path(url).startswith(build.LANGS[lang].noindex)


@by_lang
def test_language_and_locale_of_every_page(pages, lang):
    assert len(pages[lang]) > 100
    for url, html in pages[lang].items():
        assert f'<html lang="{lang}"' in html, url
        if "og:locale" in html:
            assert meta(html, "og:locale") == [build.LANGS[lang].og_locale], url


@by_lang
def test_noindex_pages_are_named_nowhere_but_the_switcher(pages, sitemap, lang):
    """Built and linked, but noindex,follow, not in the sitemap, without hreflang."""
    checked = [url for url in pages[lang] if kept_out(lang, url)]
    assert bool(checked) == bool(build.LANGS[lang].noindex)
    for url in checked:
        html, en = pages[lang][url], SITE + english_path(url)
        assert meta(html, "robots") == ["noindex, follow"], url
        assert re.findall(r'<link rel="canonical" href="([^"]+)"', html) == [url], url
        assert not hreflang(html) and not meta(html, "og:locale:alternate"), url
        assert url not in sitemap, url
        assert lang not in hreflang(pages["en"][en]) and lang not in sitemap[en], url
        assert build.LANGS[lang].og_locale not in meta(pages["en"][en], "og:locale:alternate"), url
        # Readers still get from one to the other.
        assert url[len(SITE):] in switcher(pages["en"][en]) and en[len(SITE):] in switcher(html), url


@pytest.mark.parametrize("lang", [lang for lang in build.TWIN_LANGS if build.LANGS[lang].noindex])
def test_digest_pages_are_the_noindex_ones(pages, lang):
    kept = [english_path(u) for u in pages[lang] if kept_out(lang, u)]
    assert {f"/{p.split('/')[1]}/" for p in kept} == set(build.LANGS[lang].noindex) <= set(build.DIGEST_PAGES)
    assert any(re.fullmatch(r"/archive/\d{4}-\d\d-\d\d", p) for p in kept)
    assert "/archive/" in kept


@by_lang
def test_indexable_pages_have_reciprocal_hreflang_and_sitemap_entries(pages, sitemap, lang):
    everything = {url: html for by_url in pages.values() for url, html in by_url.items()}
    listed = {url for url in sitemap if build.split_lang_path(url[len(SITE):])[0] == lang}
    indexable = {url: html for url, html in pages[lang].items() if not any("noindex" in r for r in meta(html, "robots"))}
    assert listed == set(indexable) and len(listed) > 90
    for url, html in indexable.items():
        alt = hreflang(html)
        assert alt[lang] == url and alt["en"] == alt["x-default"] == SITE + english_path(url), url
        assert sitemap[url] == alt, url
        assert re.findall(r'<link rel="canonical" href="([^"]+)"', html) == [url] == meta(html, "og:url"), url
        locales = [la.og_locale for code, la in build.LANGS.items() if code in alt and code != lang]
        assert meta(html, "og:locale:alternate") == locales, url
        for other in alt.values():
            assert hreflang(everything[other]) == alt, (url, other)


@by_lang
def test_json_ld_parses_and_names_the_page_language(pages, lang):
    for url, html in pages[lang].items():
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            data = json.loads(block)
            for node in data.get("@graph", [data]):
                if node["@type"] == "VideoObject":  # the video's languages, not the page's
                    video = build.load_videos()[node["embedUrl"].rsplit("/", 1)[1]]
                    assert node["inLanguage"] == (["en", "es"] if video.get("audio_es") else "en"), url
                else:
                    assert node.get("inLanguage", lang) == lang, (url, node["@type"])


MEDIA_RE = re.compile(r"""podcast\.xml|podcast-player|class="pp-|og:audio|AudioObject|VideoObject|video-embed"""
                      r"""|(?:href|src)="https?://[^"/]*(?:youtu|spotify|podcasts\.apple)""", re.I)


def test_no_english_media_or_social_links_where_the_language_opts_out(pages):
    langs = [lang for lang in build.TWIN_LANGS if not build.LANGS[lang].english_media]
    assert {"ru", "de", "fr"} <= set(langs)
    for lang in langs:
        own = build.SOCIALS.get(lang, {}).values()
        accounts = [url for by_name in build.SOCIALS.values() for url in by_name.values() if url not in own]
        for url, html in pages[lang].items():
            html = re.sub(r'<script type="importmap">.*?</script>', "", html)  # lists every JS module
            # The cookie policy explains YouTube cookies and links its privacy policy.
            found = MEDIA_RE.search(html) if english_path(url) != "/cookies" else None
            assert not found, (url, html[max(0, found.start() - 80):found.end() + 80])
            assert "on video" not in html, url
            assert not [a for a in accounts if a in html], url
            if english_path(url) != "/t":  # bare redirect without the shared footer
                assert all(f'href="{a}"' in html for a in own), url


@by_lang
def test_search_is_english_only(pages, lang):
    """Pagefind keeps one index per <html lang>; only English has a search page."""
    assert f"{SITE}/{lang}/search" not in pages[lang]
    assert 'href="/search"' in pages["en"][f"{SITE}/"]
    assert 'href="/search"' not in pages[lang][f"{SITE}/{lang}/"]


@by_lang
def test_digest_files_match_their_english_twin(lang):
    """Same schema as English: a date English has, in the file name, and stories
    with a title, a body and a category the site knows."""
    en = {d["date"] for d in build.load_digests()}
    files = sorted(Path(build.lang_src_dir(build.DATA_DIR, lang)).glob("*.json"))
    assert files
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        assert d["date"] == f.stem and d["date"] in en, f.name
        assert d["items"], f.name
        for item in d["items"]:
            assert item["title"] and item["body"], (f.name, item)
            assert (item.get("category") or "news").lower() in {*map(str.lower, build.CATEGORY_EMOJI), "news"}, (f.name, item["category"])


@by_lang
def test_articles_match_their_english_twin(lang):
    en = {a["slug"]: a for a in build.load_articles()}
    twins = build.load_articles(lang)
    assert {a["slug"] for a in twins} == set(en)
    for a in twins:
        assert a["date"] == en[a["slug"]]["date"] and len(a["faq"]) == len(en[a["slug"]]["faq"]), a["slug"]


@by_lang
def test_quizzes_match_their_english_twin(lang):
    en = {q["slug"] for q in build.load_quizzes()}
    assert en and {q["slug"] for q in build.load_quizzes(lang)} == en


@by_lang
def test_missing_digest_translation_only_warns(capsys, lang):
    digests = [{"date": "2026-10-01"}, {"date": "2026-10-02"}]
    build.warn_missing_digests(digests, {lang: {"digests": digests[:1]}})
    err = capsys.readouterr().err
    assert err.startswith("WARN: 1 digest(s)") and err.rstrip().endswith(": 2026-10-02")
    build.warn_missing_digests(digests, {lang: {"digests": digests}})
    assert not capsys.readouterr().err


CALC_COPY = Path(build.TEMPLATES_DIR) / "calc-copy"


@pytest.mark.parametrize("lang", [lang for lang in build.TWIN_LANGS if lang != "es"])
def test_calculator_copy_defines_what_the_templates_use(lang):
    """Spanish is inline in the templates; every other language has a file per template."""
    for template in sorted(Path(build.TEMPLATES_DIR).glob("calculator-*.html")):
        used = set(re.findall(r"\bcopy\.(\w+)", template.read_text(encoding="utf-8")))
        text = (CALC_COPY / lang / template.name).read_text(encoding="utf-8")
        assert used == set(re.findall(r"\{% (?:set|macro) (\w+)", text)), template.name


@by_lang
def test_no_untranslated_ui_strings(dist, lang):
    """The language module has a value for every key (fails until the translator is done)."""
    copy = build.LANGS[lang].copy
    empty = [k for k, v in copy.STRINGS.items() if not v or (isinstance(v, dict) and not all(v.values()))]
    for name in ("CATEGORY_META", "CATEGORY_DESCRIPTIONS"):
        empty += [f"{name}[{k}]" for k in getattr(build, name) if not getattr(copy, name).get(k)]
    empty += [name for name in ("FAQ_ITEMS", "SUBSCRIBE_FAQ_ITEMS") if not getattr(copy, name)]
    assert not empty, (len(empty), empty[:10])


@pytest.mark.parametrize("lang", [lang for lang in build.TWIN_LANGS if lang != "es"])
def test_translator_left_no_placeholders(lang):
    """Fails while a file of the language still has a "TODO <lang>" mark (English source text)."""
    root = Path(build.SCRIPT_DIR)
    files = [root / f"lang_{lang}.py", *(CALC_COPY / lang).glob("*.html"), *(root / "static" / "js").glob("*.js")]
    todo = [f.relative_to(root).as_posix() for f in files if f"TODO {lang}" in f.read_text(encoding="utf-8")]
    assert not todo, todo
    assert all(build.LANGS[lang].copy.REGIONS_IN.values())


@by_lang
def test_ui_strings_keep_placeholders_and_markup(lang):
    def shape(s):
        return sorted(re.findall(r"\{\w+\}|<[^>]+>", s))
    for key, value in build.LANGS[lang].copy.STRINGS.items():
        for text in value.values() if isinstance(value, dict) else [value]:
            if text:
                # "one" may spell the number out; everything else keeps the key's markup.
                assert shape(text) == shape(key), (key, text)
                assert (text[0] == " ", text[-1] == " ") == (key[0] == " ", key[-1] == " ") or lang == "es", (key, text)


def test_home_organization_names_only_accounts_the_language_has(pages):
    for lang, la in build.LANGS.items():
        html = pages[lang][f"{SITE}/{la.dir}"]
        graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S).group(1))["@graph"]
        org = next(n for n in graph if n["@type"] == "Organization")
        assert ("sameAs" in org) == (lang in build.SOCIALS), lang
        assert org["contactPoint"]["availableLanguage"] == ("English" if lang == "en" else [la.english_name, "English"])


# Subscriber and reader counts and "as our readers got it", per language that has none.
AUDIENCE_RE = {
    "ru": r"\d[\d ]*\+? (?:подписчик|читател)|получили (?:наши )?читатели|нас читают",
    "de": r"\d[\d.]*\+? (?:\w+ )?(?:Abonnent|Leser|Follower|(?:Newsletter-)?Empfänger|subscriber|reader|follower)"
          r"|bei unseren (?:Lesern|Abonnenten)|readers' inboxes",
    "fr": r"\d[\d ]*\+? (?:abonné|lecteur|lectrice|destinataire|subscriber|reader|follower)"
          r"|chez nos (?:lecteurs|abonnés)|readers' inboxes",
}


@pytest.mark.parametrize("lang", list(AUDIENCE_RE))
def test_new_lists_claim_no_audience(pages, lang):
    """These newsletters start from zero: no subscriber counts, no "as readers got it"."""
    for url, html in pages[lang].items():
        if english_path(url).startswith(build.DIGEST_PAGES):
            continue  # news stories may count anyone's subscribers
        text = unescape(re.sub(r"<[^>]+>", " ", html)).replace("\u00a0", " ")
        found = re.search(AUDIENCE_RE[lang], text)
        assert not found, (url, found.group(0))


@pytest.mark.parametrize("lang", list(build.LANGS))
def test_region_selects_are_alphabetical_in_the_page_language(pages, lang):
    for calc, select in (("net-salary", "f-region"), ("autonomo-tax", "f-region"),
                         ("property-buying-cost", "f-region"), ("rental-yield", "f-regionId")):
        html = pages[lang][f"{SITE}/{build.LANGS[lang].dir}calculators/{calc}"]
        options = re.search(rf'<select id="{select}">(.*?)</select>', html, re.S).group(1)
        labels = re.findall(r"<option[^>]*>([^<]+)", options)
        assert len(labels) >= 17 and options.count(" selected") == 1
        assert labels == [re.sub(r"<[^>]+>", "", x).strip() for x in build.alphabetical(options).splitlines()], calc
    if lang == "ru":
        assert labels == sorted(labels, key=lambda x: x.casefold().replace("-", " "))
        assert labels.index("Валенсийское сообщество") < labels.index("Галисия") < labels.index("Сеута") < labels.index("Эстремадура")


@by_lang
def test_quiz_flow_pages_switch_to_their_twins(pages, sitemap, lang):
    """Signup steps and results: noindex, without hreflang, but the switcher keeps the reader on the page."""
    paths = build.quiz_flow_paths(lang)
    assert len(paths) >= 14
    for path in paths:
        url = SITE + build.lang_path(lang, path)
        html = pages[lang][url]
        assert meta(html, "robots") == ["noindex, nofollow"] and not hreflang(html) and url not in sitemap, url
        for code in build.LANGS:
            if code != lang:
                assert build.lang_path(code, path) in switcher(html), url


def test_search_is_noindex_and_crawlable(pages, sitemap):
    """Google only sees the noindex when robots.txt lets it fetch the page."""
    assert meta(pages["en"][SITE + "/search"], "robots") == ["noindex, nofollow"]
    assert SITE + "/search" not in sitemap
    assert "Disallow" not in (Path(build.SCRIPT_DIR) / "robots.txt").read_text(encoding="utf-8")


@pytest.mark.parametrize("lang", [lang for lang in build.TWIN_LANGS if lang != "es"])
def test_calculator_lastmod_follows_the_language_copy(monkeypatch, lang):
    """Editing one language's copy dates that language's page, not the others."""
    monkeypatch.setattr(build, "git_lastmod", lambda *paths: paths)
    for calc in build.CALC_SOURCES:
        own, en = build.calc_lastmod(calc, lang=lang), build.calc_lastmod(calc)
        extra = set(own) - set(en)
        assert len(extra) == 1 and extra.pop().startswith(f"templates/calc-copy/{lang}/calculator-"), calc
        assert build.calc_lastmod(calc, lang="es") == en
    for calc in build.CALC_AMOUNT_SOURCES:
        assert any(p.startswith(f"templates/calc-copy/{lang}/") and p.endswith("-amount.html")
                   for p in build.calc_lastmod(calc, amount_page=True, lang=lang)), calc


@pytest.mark.parametrize("lang", list(build.LANGS))
def test_unsubscribe_links_only_its_own_social_accounts(pages, lang):
    html = pages[lang][f"{SITE}/{build.LANGS[lang].dir}unsubscribe"]
    own = set(build.SOCIALS.get(lang, {}).values())
    # The page's own block: the footer links the same accounts. Without accounts there is none.
    block = re.search(r'<div class="unsub-social">(.*?)</div>', html, re.S)
    assert set(re.findall(r'href="([^"]+)"', block.group(1)) if block else []) == own
    # Nowhere on the page an account of another language.
    assert not [url for accounts in build.SOCIALS.values() for url in accounts.values() if url not in own and f'href="{url}"' in html]
