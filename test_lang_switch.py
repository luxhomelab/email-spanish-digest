"""Header language switcher (language_links() in build.py, rendered by
partials/lang-switch.html): each other language links to the page's twin when
TWIN_PATHS has one (indexed or not), else to that language's home; the current
language is marked aria-current and is not a link. The list sits in a <details>
whose closed state shows the current code only."""
import re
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
                       pub_date=build.pub_date, listmonk_form_action="/x", listmonk_list_uuids={"en": "u-en", "es": "u-es", "ru": "u-ru", "de": "u-de"})
    return env


@pytest.fixture
def site(env, tmp_path, monkeypatch):
    """Digests 2026-10-17 (all languages), ES_ONLY (EN + ES) and EN_ONLY."""
    monkeypatch.setattr(build, "OUT_DIR", str(tmp_path))
    monkeypatch.setattr(build, "ARCHIVE_DIR", str(tmp_path / "archive"))
    dates = {"en": ("2026-10-17", ES_ONLY, EN_ONLY), "es": ("2026-10-17", ES_ONLY), "ru": ("2026-10-17",), "de": ("2026-10-17",)}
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
        ("en", "EN", "English"), ("es", "ES", "Español"), ("ru", "RU", "Русский"), ("de", "DE", "Deutsch")]
    assert [l["href"] for l in links] == ["/privacy", "/es/privacy", "/ru/privacy", "/de/privacy"]
    assert [l["current"] for l in links] == [False, False, True, False]
    assert [l["href"] for l in build.language_links("en")] == ["/", "/es/", "/ru/", "/de/"]


def test_digest_with_twins_links_every_way(site):
    path = "/archive/2026-10-17"
    _, current, links = _switch(site("archive/2026-10-17.html"))
    assert (current, links) == (["en"], {"es": "/es" + path, "ru": "/ru" + path, "de": "/de" + path})
    assert _switch(site("es/archive/2026-10-17.html")) == ("Idioma", ["es"], {"en": path, "ru": "/ru" + path, "de": "/de" + path})
    # The Russian page is noindex (no hreflang), but the switcher still links it both ways.
    _, current, links = _switch(site("ru/archive/2026-10-17.html"))
    assert (current, links) == (["ru"], {"en": path, "es": "/es" + path, "de": "/de" + path})


def test_page_with_a_twin_in_one_other_language(site):
    path = f"/archive/{ES_ONLY}"
    assert _switch(site(f"archive/{ES_ONLY}.html"))[2] == {"es": "/es" + path, "ru": "/ru/", "de": "/de/"}
    assert _switch(site(f"es/archive/{ES_ONLY}.html"))[2] == {"en": path, "ru": "/ru/", "de": "/de/"}


def test_english_only_pages_link_the_homes(site, env):
    assert _switch(site(f"archive/{EN_ONLY}.html"))[2] == {"es": "/es/", "ru": "/ru/", "de": "/de/"}
    search = env.get_template("search.html").render(crumbs=[])
    assert _switch(search) == ("Language", ["en"], {"es": "/es/", "ru": "/ru/", "de": "/de/"})


def test_legal_pages_set_alt_path_for_header(env):
    """alt_path set at template top level reaches the header (and hreflang)."""
    for lang, template in (("en", "privacy.html"), ("es", "es/privacy.html"), ("ru", "ru/privacy.html"), ("de", "de/privacy.html")):
        hrefs = {"en": "/privacy", "es": "/es/privacy", "ru": "/ru/privacy", "de": "/de/privacy"}
        del hrefs[lang]
        assert _switch(env.get_template(template).render())[2] == hrefs


def test_closed_control_names_the_current_language(env):
    """Visible: the code. Screen readers: "Language" in the page language, then
    the language's own name."""
    for lang, template, code, name in (("en", "privacy.html", "EN", "English"), ("es", "es/privacy.html", "ES", "Español"),
                                       ("ru", "ru/privacy.html", "RU", "Русский"),
                                       ("de", "de/privacy.html", "DE", "Deutsch")):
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
