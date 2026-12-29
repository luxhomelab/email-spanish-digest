"""Header language switcher (language_links() in build.py, rendered by
partials/lang-switch.html): each other language links to the page's twin when
TWIN_PATHS has one (indexed or not), else to that language's home; the current
language is marked aria-current and is not a link. The list sits in a <details>
whose closed state shows the current code only."""
import json
import re
import subprocess
from pathlib import Path

import jinja2
import pytest

import build

ES_ONLY = "2026-10-16"  # English edition translated into Spanish only
EN_ONLY = "2026-10-15"  # English edition with no translation


def _raw(date):
    return {"date": date, "subject": "Rents", "items": [{"title": "Rents rise", "body": "Up.", "category": "housing"}]}


@pytest.fixture
def env(monkeypatch):
    monkeypatch.setattr(build, "TWIN_PATHS", {k: set(v) for k, v in build.TWIN_PATHS.items()})
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(build.TEMPLATES_DIR), autoescape=True)
    build.register_i18n(env)
    env.globals.update(current_year=2026, asset_version="t", js_version="t", js_importmap="{}",
                       site_url=build.SITE_URL, analytics_enabled=False, site_socials=[], turnstile_enabled=False,
                       pub_date=build.pub_date, listmonk_form_action="/x", listmonk_list_uuids={"en": "u-en", "es": "u-es", "ru": "u-ru", "de": "u-de", "fr": "u-fr"})
    return env


@pytest.fixture
def site(env, tmp_path, monkeypatch):
    """Digests 2026-10-17 (all languages), ES_ONLY (EN + ES) and EN_ONLY."""
    monkeypatch.setattr(build, "OUT_DIR", str(tmp_path))
    monkeypatch.setattr(build, "ARCHIVE_DIR", str(tmp_path / "archive"))
    dates = {"en": ("2026-10-17", ES_ONLY, EN_ONLY), "es": ("2026-10-17", ES_ONLY), "ru": ("2026-10-17",), "de": ("2026-10-17",), "fr": ("2026-10-17",)}
    digests = {lang: [build.digest_context(_raw(d), lang) for d in ds] for lang, ds in dates.items()}
    for lang in build.TWIN_LANGS:
        build.register_twins(lang, digests[lang], build.collect_categories(digests["en"]))
    for lang, items in digests.items():
        build.attach_digest_hubs(items, (), lang=lang)
        build.attach_related(items)
        build.attach_share(items)
        build.render_digests(env, items, lang=lang)
    return lambda rel: (tmp_path / rel).read_text(encoding="utf-8")


def _switch(html):
    """(nav aria-label, current language, {lang: href} of the links)."""
    nav = re.search(r'<nav class="lang-switch" aria-label="([^"]+)">(.*?)</nav>', html, re.S)
    assert nav, "no language switcher"
    assert re.search(r'<details class="lang-drop">\s*<summary>', nav.group(2)), "the list must open without JavaScript"
    current = re.findall(r'<span aria-current="true" lang="(\w+)">', nav.group(2))
    links = re.findall(r'<a href="([^"]+)" hreflang="(\w+)" lang="\2"', nav.group(2))
    return nav.group(1), current, {lang: href for href, lang in links}


def test_language_links_data():
    """What the switcher template gets: every language, in registry order."""
    links = build.language_links("ru", "/privacy")
    assert [(l["code"], l["label"], l["name"]) for l in links] == [
        ("en", "EN", "English"), ("es", "ES", "Español"), ("ru", "RU", "Русский"), ("de", "DE", "Deutsch"), ("fr", "FR", "Français")]
    assert [l["href"] for l in links] == ["/privacy", "/es/privacy", "/ru/privacy", "/de/privacy", "/fr/privacy"]
    assert [l["current"] for l in links] == [False, False, True, False, False]
    assert [l["href"] for l in build.language_links("en")] == ["/", "/es/", "/ru/", "/de/", "/fr/"]


def test_digest_with_twins_links_every_way(site):
    path = "/archive/2026-10-17"
    _, current, links = _switch(site("archive/2026-10-17.html"))
    assert (current, links) == (["en"], {"es": "/es" + path, "ru": "/ru" + path, "de": "/de" + path, "fr": "/fr" + path})
    assert _switch(site("es/archive/2026-10-17.html")) == ("Idioma", ["es"], {"en": path, "ru": "/ru" + path, "de": "/de" + path, "fr": "/fr" + path})
    # The Russian page is noindex (no hreflang), but the switcher still links it both ways.
    _, current, links = _switch(site("ru/archive/2026-10-17.html"))
    assert (current, links) == (["ru"], {"en": path, "es": "/es" + path, "de": "/de" + path, "fr": "/fr" + path})


def test_page_with_a_twin_in_one_other_language(site):
    path = f"/archive/{ES_ONLY}"
    assert _switch(site(f"archive/{ES_ONLY}.html"))[2] == {"es": "/es" + path, "ru": "/ru/", "de": "/de/", "fr": "/fr/"}
    assert _switch(site(f"es/archive/{ES_ONLY}.html"))[2] == {"en": path, "ru": "/ru/", "de": "/de/", "fr": "/fr/"}


def test_english_only_pages_link_the_homes(site, env):
    assert _switch(site(f"archive/{EN_ONLY}.html"))[2] == {"es": "/es/", "ru": "/ru/", "de": "/de/", "fr": "/fr/"}
    search = env.get_template("search.html").render(crumbs=[])
    assert _switch(search) == ("Language", ["en"], {"es": "/es/", "ru": "/ru/", "de": "/de/", "fr": "/fr/"})


def test_legal_pages_set_alt_path_for_header(env):
    """alt_path set at template top level reaches the header (and hreflang)."""
    for lang, template in (("en", "privacy.html"), ("es", "es/privacy.html"), ("ru", "ru/privacy.html"), ("de", "de/privacy.html"), ("fr", "fr/privacy.html")):
        hrefs = {"en": "/privacy", "es": "/es/privacy", "ru": "/ru/privacy", "de": "/de/privacy", "fr": "/fr/privacy"}
        del hrefs[lang]
        assert _switch(env.get_template(template).render())[2] == hrefs


@pytest.mark.parametrize("page", ["confirm", "success", "unsubscribe"])
def test_signup_pages_switch_to_their_twins(env, page):
    """noindex pages: the switcher links the exact twins, and no hreflang."""
    for code, language in build.LANGS.items():
        html = env.get_template(f"{language.dir}{page}.html").render()
        assert _switch(html)[2] == {other: build.lang_path(other, f"/{page}") for other in build.LANGS if other != code}
        assert 'rel="alternate" hreflang' not in html
        assert re.search(r'<meta name="robots" content="noindex', html)


# Runs the 404 page's script against a stand-in DOM and prints what it changed.
DOM_404 = r"""
const made = () => ({attrs: {}, textContent: '', setAttribute(k, v) { this.attrs[k] = v; }, getAttribute(k) { return this.attrs[k]; },
                     replaceWith(n) { this.replacement = n; }});
const texts = ['heading', 'subtitle', 'back', 'today', 'archive', 'about'].map(k => Object.assign(made(), {attrs: {'data-k': k}}));
const home = made(), crumb = made(), to = made(), from = made(), nav = made(), name = made(), last = {}, first = {};
to.textContent = 'native'; from.textContent = 'English';
nav.querySelector = s => s.startsWith('a[') ? to : s.startsWith('span[') ? from
    : {lastChild: last, querySelector: () => ({firstChild: first, querySelector: () => name})};
const regions = [made(), made(), made()], logo = made(), signup = made(), later = [];
const all = {'.about [data-k]': texts, '.site-header,.site-footer,.cookie-banner': regions, '.brand': [logo],
    'a[href="/subscribe"]': [signup]};
const document = {documentElement: {lang: 'en'}, title: 'en', createElement: made,
    addEventListener: (event, fn) => later.push(fn), querySelectorAll: s => all[s],
    querySelector: s => ({'.breadcrumbs a': home, '.crumb-current': crumb, '.lang-switch': nav})[s]};
const location = {pathname: process.argv[1]};
"""


@pytest.mark.parametrize("path", ["/es/nope", "/ru/a/b", "/de", "/nope", "/estonia", "/constructor"])
def test_404_speaks_the_language_of_the_path(env, path):
    """GitHub Pages serves the root 404.html for every wrong URL."""
    for twins in build.TWIN_PATHS.values():  # a copy (env); the build registers this one
        twins.add("/archive/")
    html = env.get_template("404.html").render(crumbs=[{"name": "Home", "url": "/"}, {"name": "Not found", "url": "/404", "current": True}])
    assert '<html lang="en"' in html and "Lost in Spain?</h1>" in html  # the no-JavaScript page
    script = re.search(r"<script data-404-i18n>(.*?)</script>", html, re.S).group(1)
    for part in ('class="site-header"', 'class="site-footer"', 'class="cookie-banner"', 'class="brand"', 'href="/subscribe"'):
        assert part in html
    report = ("later.forEach(fn => fn()); console.log(JSON.stringify({lang: document.documentElement.lang, title: document.title,"
              " texts: texts.map(e => e.textContent), hrefs: texts.map(e => e.attrs.href).concat(home.attrs.href),"
              " crumbs: [home.textContent, crumb.textContent], current: from.replacement && to.replacement.attrs.lang,"
              " code: last.textContent, switcher: nav.attrs.lang, regions: regions.map(e => e.attrs.lang),"
              " header: [logo.attrs.href, signup.attrs.href]}))")
    out = json.loads(subprocess.run(["node", "-e", DOM_404 + script + report, "--", path], check=True,
                                    capture_output=True, encoding="utf-8").stdout)
    code = path.split("/")[1]
    if code not in build.TWIN_LANGS:
        assert out["lang"] == "en" and out["title"] == "en" and not any(out["texts"])
        assert out["header"] == [None, None] and not any(out["regions"])
        return
    assert (out["lang"], out["current"], out["code"]) == (code, code, code.upper())
    assert out["title"] == build.tr(code, "Page not found — Spanified")
    assert out["texts"][0] == build.tr(code, "Lost in Spain?") and all(out["texts"])
    assert out["crumbs"] == [build.tr(code, "Home"), build.tr(code, "Not found")]
    home = f"/{code}/"
    assert out["regions"] == ["en"] * 3 and out["switcher"] == code
    assert out["header"] == [home, f"/{code}/subscribe"]
    assert out["hrefs"] == [None, None, None, home, f"/{code}/archive/", f"/{code}/about", home]


def test_closed_control_names_the_current_language(env):
    """Visible: the code. Screen readers: "Language" in the page language, then
    the language's own name."""
    for lang, template, code, name in (("en", "privacy.html", "EN", "English"), ("es", "es/privacy.html", "ES", "Español"),
                                       ("ru", "ru/privacy.html", "RU", "Русский"),
                                       ("de", "de/privacy.html", "DE", "Deutsch"),
                                       ("fr", "fr/privacy.html", "FR", "Français")):
        summary = re.search(r'<details class="lang-drop">\s*<summary>(.*?)</summary>', env.get_template(template).render(), re.S)
        label = build.tr(lang, "Language")
        assert summary.group(1) == f'<span class="sr-only">{label}: <span lang="{lang}">{name}</span> </span>{code}'


def test_list_takes_any_number_of_languages(env, monkeypatch):
    """A new language is data only: the template prints whatever it gets."""
    fake = [{"code": f"x{i}", "label": f"X{i}", "name": f"Lang {i}", "href": f"/x{i}/", "current": i == 3} for i in range(8)]
    monkeypatch.setattr(build, "language_links", lambda lang, path=None: fake)
    _, current, links = _switch(env.get_template("privacy.html").render())
    assert (current, links) == (["x3"], {f"x{i}": f"/x{i}/" for i in range(8) if i != 3})


def test_css_prints_no_words():
    """Words in ::before/::after come from the markup (attr()), where they are translated."""
    css = (Path(__file__).parent / "static/css/main.css").read_text(encoding="utf-8")
    words = [v for v in re.findall(r'content:\s*"([^"]*)"', css) if re.search(r"[^\W\d_]", re.sub(r"\\[0-9A-Fa-f]{1,6}", "", v))]
    assert words == ["ESPAÑA AL DÍA"]  # the Spanish edition's name
