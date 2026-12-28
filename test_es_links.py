"""Internal-link audit over a full build. Hard rule: translated pages (/es/,
/ru/) never link an English page (only hreflang alternates and the language
switcher may), every such URL resolves with its #anchor, English pages never
link into a translation, and translated pages carry the same suggestion blocks
as their English twins."""
import html
import json
import re
from collections import Counter
from urllib.parse import urldefrag, urlsplit

import pytest

import build

by_lang = pytest.mark.parametrize("lang", build.TWIN_LANGS)

SITE = "https://spanified.com"
ASSET_RE = re.compile(r"\.(css|js|json|png|jpe?g|webp|svg|ico|xml|txt|mp3|woff2?|pdf|webmanifest)$", re.I)
HREF_RE = re.compile(r"""<a\b[^>]*?\shref\s*=\s*(?:"([^"]*)"|'([^']*)')[^>]*>""", re.I | re.S)
ID_RE = re.compile(r"""\sid\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
SWITCH_RE = re.compile(r"""<nav\b[^>]*lang-switch[^>]*>.*?</nav>""", re.S | re.I)


def url_to_file(dist, path):
    """Served URL path -> built file (GitHub Pages: x.html or x/index.html)."""
    rel = path.strip("/")
    for cand in ((dist / "index.html",) if not rel else (dist / f"{rel}.html", dist / rel / "index.html")):
        if cand.is_file():
            return cand
    return None


def normalize(href, page_path):
    """Return (path, fragment) for an internal link, else None."""
    href = html.unescape(href).strip()
    if href.startswith(SITE):
        href = href[len(SITE):] or "/"
    if href.startswith("#"):
        return page_path, href[1:]
    if not href.startswith("/") or href.startswith("//"):
        return None
    path, frag = urldefrag(urlsplit(href).path + ("#" + urlsplit(href).fragment if urlsplit(href).fragment else ""))
    path = path or "/"
    if path != "/":
        path = path.rstrip("/") or "/"
        if path.endswith("/index.html"):
            path = path[: -len("index.html")] or "/"
        elif path.endswith(".html"):
            path = path[: -len(".html")]
    if ASSET_RE.search(path) or path.startswith("/static/") or path.startswith("/og/"):
        return None
    return path, frag


def page_links(text, page_path):
    """Yield (path, fragment) of body links, switcher excluded (hreflang lives in <link>, not <a>)."""
    text = SWITCH_RE.sub("", text)
    for m in HREF_RE.finditer(text):
        n = normalize(m.group(1) or m.group(2) or "", page_path)
        if n:
            yield n


def ids_of(text):
    return {m.group(1) or m.group(2) for m in ID_RE.finditer(text)} | {
        m.group(1) or m.group(2) for m in re.finditer(r"""<a\b[^>]*\sname\s*=\s*(?:"([^"]*)"|'([^']*)')""", text)}


def pages(dist, sub):
    root = dist / sub if sub else dist
    for f in sorted(root.rglob("*.html")):
        rel = f.relative_to(dist).as_posix()[:-5]
        if rel.endswith("index"):
            rel = rel[:-5]
        path = "/" + rel.strip("/")
        if sub == "" and is_translated(path):
            continue
        yield path, f


def page_path_of(f, dist):
    rel = f.relative_to(dist).as_posix()[:-5]
    if rel.endswith("index"):
        rel = rel[:-5]
    return "/" + rel.strip("/")


HREFLANG_LINK_RE = re.compile(r"""<link\b[^>]*\bhreflang\s*=[^>]*>""", re.I)
TAG_RE = re.compile(r"""<[a-zA-Z][^>]*>""", re.S)
ATTR_RE = re.compile(r"""\s([\w:.-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')""")
SCRIPT_RE = re.compile(r"""<script\b([^>]*)>(.*?)</script>""", re.S | re.I)
JS_PATH_RE = re.compile(r"""["'`](/[^"'`\s]*|https://spanified\.com[^"'`\s]*)["'`]""")
# URLs embedded inside a longer JSON-LD text value: a markdown link
# "[label](/path)" or a bare site URL in prose (e.g. FAQ answer text).
EMBEDDED_URL_RE = re.compile(r"""\]\((/[^)\s]*|https://spanified\.com[^)\s]*)\)|(https://spanified\.com[^\s"')\]]*[^\s"')\].,;:!?])""")


def in_lang(path, lang):
    return path == f"/{lang}" or path.startswith(f"/{lang}/")


def is_translated(path):
    return any(in_lang(path, lang) for lang in build.TWIN_LANGS)


def json_strings(node, key=""):
    """(key, value) of every string in a parsed JSON-LD tree."""
    if isinstance(node, dict):
        for k, v in node.items():
            yield from json_strings(v, k)
    elif isinstance(node, list):
        for v in node:
            yield from json_strings(v, key)
    elif isinstance(node, str):
        yield key, node


def internal_urls(text, page_path):
    """(where, path, fragment) of every internal page URL on a page: any tag
    attribute (href, src, action, content, value, data-*...), every string in
    JSON-LD, and quoted paths in inline scripts. Exempt: the language switcher
    and <link rel=alternate hreflang> (the hard rule's only English links);
    static assets drop out in normalize()."""
    text = HREFLANG_LINK_RE.sub("", SWITCH_RE.sub("", text))
    for attrs, code in SCRIPT_RE.findall(text):
        if "ld+json" in attrs:
            # "@id" fragments name graph nodes (#org, #website), not HTML ids.
            strings = []
            for k, v in json_strings(json.loads(code)):
                strings.append(("json-ld @id" if k == "@id" else "json-ld", v))
                if not v.startswith(("/", SITE)):
                    strings += [("json-ld text", m.group(1) or m.group(2)) for m in EMBEDDED_URL_RE.finditer(v)]
        else:
            strings = (("script", m.group(1)) for m in JS_PATH_RE.finditer(code))
        for where, u in strings:
            n = normalize(u, page_path) if u.startswith(("/", SITE)) else None
            if n:
                yield where, *n
    for tag in TAG_RE.findall(SCRIPT_RE.sub("", text)):
        name = tag[1:].split(None, 1)[0].rstrip(">/").lower()
        for m in ATTR_RE.finditer(tag):
            value = m.group(2) if m.group(2) is not None else m.group(3)
            if not value.startswith(("/", SITE)):
                continue
            n = normalize(value, page_path)
            if n:
                yield f"<{name} {m.group(1)}>", *n


@by_lang
def test_translated_pages_never_link_english(dist, lang):
    """Hard rule: no URL of another language anywhere on /<lang>/ pages (noindex
    flow pages included), and every /<lang>/ URL resolves, #anchors included."""
    problems = Counter()
    examples = {}
    ids_cache = {}

    def fail(kind, src, target):
        problems[kind] += 1
        examples.setdefault(kind, []).append(f"{src} -> {target}")

    def page_ids(f):
        if f not in ids_cache:
            ids_cache[f] = ids_of(f.read_text(encoding="utf-8"))
        return ids_cache[f]

    for f in sorted((dist / lang).rglob("*.html")):
        src = page_path_of(f, dist)
        for where, path, frag in internal_urls(f.read_text(encoding="utf-8"), src):
            if not in_lang(path, lang):
                fail(f"foreign URL in {where}", src, path)
                continue
            target = url_to_file(dist, path)
            if target is None:
                fail(f"broken URL in {where}", src, path)
            elif frag and where not in ("script", "json-ld @id") and frag not in page_ids(target):
                fail(f"missing anchor in {where}", src, f"{path}#{frag}")
    assert not problems, "\n".join(f"{k}: {n}\n  " + "\n  ".join(examples[k][:15]) for k, n in problems.items())


def test_guard_catches_english_urls():
    """The scanner sees every channel the rule covers and skips the exemptions."""
    page = """<html><head>
<link rel="canonical" href="https://spanified.com/terms">
<meta property="og:url" content="https://spanified.com/quiz/ai-or-real">
<link rel="alternate" hreflang="en" href="https://spanified.com/">
<link rel="alternate" type="application/rss+xml" href="/podcast.xml">
<script type="application/ld+json">{"publisher": {"@id": "https://spanified.com/#org", "url": "https://spanified.com/"},
 "itemListElement": [{"item": "https://spanified.com/category/work"}],
 "text": "Usa la [calculadora](/calculators/autonomo-tax) o https://spanified.com/articles/x."}</script>
</head><body>
<nav class="lang-switch" aria-label="Idioma"><a href="/subscribe" hreflang="en">EN</a></nav>
<form action="/subscribe"><input type="hidden" name="next" value="https://spanified.com/confirm"></form>
<iframe src="/calculators/net-salary"></iframe><img src="/static/img/x.png">
<script>location.assign('/archive/')</script>
<a href="/es/archive/">ok</a></body></html>"""
    found = sorted((w, p) for w, p, _ in internal_urls(page, "/es/x") if not in_lang(p, "es"))
    assert found == sorted([
        ("<link href>", "/terms"), ("<meta content>", "/quiz/ai-or-real"),
        ("json-ld @id", "/"), ("json-ld", "/"), ("json-ld", "/category/work"),
        ("json-ld text", "/calculators/autonomo-tax"), ("json-ld text", "/articles/x"),
        ("<form action>", "/subscribe"), ("<input value>", "/confirm"),
        ("<iframe src>", "/calculators/net-salary"), ("script", "/archive"),
    ])


def test_english_pages_do_not_link_to_translations(dist):
    bad = []
    for f in sorted(dist.rglob("*.html")):
        src = page_path_of(f, dist)
        if is_translated(src):
            continue
        for path, _ in page_links(f.read_text(encoding="utf-8"), src):
            if is_translated(path):
                bad.append(f"{src} -> {path}")
    assert not bad, "\n".join(bad[:30])


# --- Linking parity with English ----------------------------------------------------
# Suggestion blocks, counted per page by their markup. Digest story lines come
# from the English twin story (attach_twin_links) plus the keyword match of
# its own language, so a translated digest has at least the English count; every other page
# type renders the same blocks from shared data, so the counts are equal.
BLOCKS = {
    "guide line": 'class="story-guide"',
    "calculator line": 'class="story-guide story-tool"',
    "calculator card": 'class="hub-calculator"',
    "guide card": 'class="hub-guide"',
    "breadcrumb": 'class="breadcrumbs"',
    "day nav": 'class="day-nav',
    "amount prev/next": 'class="ns-seo-',
    "other quiz card": 'class="quiz-other"',
}
CHROME_RE = re.compile(r"<header\b.*?</header>|<footer\b.*?</footer>|<script\b.*?</script>|<head>.*?</head>", re.S | re.I)
LINK_KIND_RE = re.compile(r"""<a\b[^>]*\shref="(?:https://spanified\.com)?(/[^"#?]*)""", re.I)


def link_profile(f, skip=()):
    """Block counts plus body links by section (language prefix dropped).
    Links to the paths in skip are not counted."""
    text = f.read_text(encoding="utf-8")
    prof = Counter({k: text.count(v) for k, v in BLOCKS.items()})
    for path in LINK_KIND_RE.findall(CHROME_RE.sub("", text)):
        path = re.sub(rf"^/(?:{'|'.join(build.TWIN_LANGS)})(?=/|$)", "", path) or "/"
        if path not in skip and not ASSET_RE.search(path) and not path.startswith(("/static/", "/og/")):
            prof["links to /" + (path.split("/")[1] or "")] += 1
    return prof


SAMPLE = [
    "archive/2026-05-08", "archive/2026-06-15", "archive/2026-07-13", "archive/2026-10-20", "archive/2026-11-23",
    "archive/index", "archive/2", "category/property", "category/taxes",
    "articles/autonomo-taxes-spain", "articles/spain-property-guide", "articles/how-spain-votes", "articles/index",
    "calculators/net-salary", "calculators/autonomo-tax", "calculators/rental-yield",
    "calculators/property-buying-cost", "calculators/electricity-bill",
    "calculators/net-salary-1200-euros-per-month", "calculators/rental-yield-300000-euros-property",
    "quiz/ai-or-real", "quiz/spanish-law-or-myth", "index", "about", "editor", "contact",
    "subscribe", "confirm", "success", "unsubscribe", "terms",
]
# Deliberate content gaps: the podcast player (English audio) is not on
# translated digests.
SKIP = {"links to /podcast"}


@by_lang
def test_linking_parity_sample(dist, lang):
    # The translation of an edition comes after the English one, so until then a
    # category page has fewer stories. That is not a missing link.
    untranslated = {f"/archive/{f.stem}" for f in (dist / "archive").glob("20*.html")
                    if not (dist / lang / "archive" / f.name).is_file()}
    bad = []
    for rel in SAMPLE:
        en, es = dist / f"{rel}.html", dist / lang / f"{rel}.html"
        assert en.is_file() and es.is_file(), rel
        a = link_profile(en, untranslated if rel.startswith("category/") else ())
        b = link_profile(es)
        digest = rel.startswith("archive/20")
        for k in sorted(set(a) | set(b)):
            if k in SKIP:
                continue
            if digest and k in ("guide line", "calculator line", "calculator card", "guide card",
                                "links to /articles", "links to /calculators"):
                continue  # compared as a total below
            if k == "links to /articles" and b[k] > a[k]:
                continue  # a translation's own copy may point to one more guide
            if a[k] != b[k]:
                bad.append(f"{rel}: {k} en={a[k]} {lang}={b[k]}")
        if digest:
            if a["calculator line"] != b["calculator line"]:
                bad.append(f"{rel}: calculator lines en={a['calculator line']} {lang}={b['calculator line']}")
            keys = ("guide line", "calculator line", "calculator card", "guide card")
            if sum(b[k] for k in keys) < sum(a[k] for k in keys):
                bad.append(f"{rel}: fewer suggestions en={[a[k] for k in keys]} {lang}={[b[k] for k in keys]}")
    assert not bad, "\n".join(bad)


@by_lang
def test_every_translated_digest_has_the_english_suggestions(dist, lang):
    """All digests: same calculator lines, and no fewer suggestion links."""
    keys = ("guide line", "calculator line", "calculator card", "guide card")
    bad = []
    for page in sorted((dist / lang / "archive").glob("20??-??-??.html")):
        a, b = link_profile(dist / "archive" / page.name), link_profile(page)
        if a["calculator line"] != b["calculator line"] or sum(b[k] for k in keys) < sum(a[k] for k in keys):
            bad.append(f"{page.stem}: en={[a[k] for k in keys]} {lang}={[b[k] for k in keys]}")
    assert not bad, "\n".join(bad[:20])


SITE_NAV_RE = re.compile(r"""<nav class="site-nav".*?</nav>""", re.S)
FOOTER_SOC_RE = re.compile(r"""<a class="soc"[^>]*\shref="([^"]+)\"""")


def test_spanish_header_and_socials(dist):
    """Spanish pages carry the full header nav (every item an /es/ link, no
    English-only search) and the Spanish edition's own social accounts;
    English pages keep the English accounts."""
    en_page = (dist / "archive" / "index.html").read_text(encoding="utf-8")
    en_nav = HREF_RE.findall(SITE_NAV_RE.search(en_page).group(0))
    for f in [dist / "es" / "index.html", dist / "es" / "archive" / "index.html",
              dist / "es" / "calculators" / "net-salary.html", dist / "es" / "about.html"]:
        text = f.read_text(encoding="utf-8")
        nav = [a or b for a, b in HREF_RE.findall(SITE_NAV_RE.search(text).group(0))]
        assert all(in_lang(h, "es") for h in nav), (f, nav)
        assert len(nav) == len(en_nav) - 1, (f, nav)  # all but /search
        assert FOOTER_SOC_RE.findall(text) == [
            "https://www.threads.com/@spaindailyes", "https://www.reddit.com/r/EspanaAlDia/",
            "https://www.facebook.com/spaindailyes"], f
    assert FOOTER_SOC_RE.findall(en_page) == [
        "https://www.threads.com/@spaindaily", "https://www.reddit.com/r/SpainDaily/",
        "https://www.facebook.com/spanified"]
