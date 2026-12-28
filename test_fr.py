"""French specifics: plurals, dates and numbers, story keywords, the newsletter
list, no social block while it has no accounts, and a noindex archive."""
import pytest

import build
import lang_fr
from test_subscribe_form_partial import _args, _render

NBSP = "\u00a0"


@pytest.mark.parametrize("n, form", [(0, "one"), (1, "one"), (2, "other"), (21, "other"), (None, "other")])
def test_plural(n, form):
    assert lang_fr.plural(n) == form


def test_dates_and_numbers():
    assert build.display_date("2026-12-22", "fr") == "22 décembre 2026"
    assert build.display_date("2026-03-01", "fr") == "1er mars 2026"
    assert build.short_day("2026-08-01", "fr") == "1er août"
    assert build.display_date("2026-03-01", "de") == "1. März 2026"  # the ordinal is French only
    assert build.eur(300000, "fr") == f"300{NBSP}000{NBSP}€"
    assert build.per_month(build.eur(1500, "fr"), "fr") == f"1{NBSP}500{NBSP}€/mois"
    assert build.ypct(7.7, lang="fr") == f"7,7{NBSP}%"
    assert build.number(1234.5, 2, "fr") == f"1{NBSP}234,50"


# keyword, texts it must find, texts it must not
KEYWORDS = [
    ("loyer", ["Les loyers montent", "le prix du loyer"], ["un employé loyal"]),
    ("logement social", ["un logement social"], ["logement ancien"]),
    ("d'Hondt", ["la méthode d’Hondt", "méthode d'Hondt"], ["Honda"]),
    ("ITP", ["l’ITP baisse"], ["ITPS"]),
    ("travailleur indépendant", ["les travailleurs indépendants"], ["la justice indépendante"]),
]


@pytest.mark.parametrize("keyword, hits, misses", KEYWORDS)
def test_keyword_matches_singular_and_plural(keyword, hits, misses):
    count = build._keyword_counter([keyword], "fr")
    assert [t for t in hits if not count(t)] == []
    assert [t for t in misses if count(t)] == []


def test_form_posts_to_the_french_list(monkeypatch):
    assert build.listmonk_list_uuid(_args(), "fr") == build.LISTMONK_PROD_FR_LIST_UUID
    assert build.listmonk_list_uuid(_args(listmonk="local"), "fr") == ""  # no dev list yet
    monkeypatch.setitem(build.TWIN_PATHS, "fr", {"/confirm", "/privacy", "/terms"})
    html = _render(page_lang="fr")
    assert '<input type="hidden" name="lang" value="fr">' in html
    assert '<input type="hidden" name="l" value="u-fr">' in html
    assert f'name="next" value="{build.SITE_URL}/fr/confirm"' in html


def test_no_social_block_without_accounts(dist):
    if build.SOCIALS.get("fr"):
        pytest.skip("the French edition has accounts now")
    for page in ("index", "success", "unsubscribe", "subscribe"):
        html = (dist / "fr" / f"{page}.html").read_text(encoding="utf-8")
        assert 'class="footer-social"' not in html and "Suivez" not in html, page


def test_archive_is_noindex_and_categories_are_indexed(dist):
    sitemap = (dist / "sitemap.xml").read_text(encoding="utf-8")
    for path, indexed in (("archive/", False), ("archive/2026-10-17", False), ("category/economy", True)):
        f = dist / "fr" / (path + "index.html" if path.endswith("/") else path + ".html")
        head = f.read_text(encoding="utf-8").split("</head>")[0]
        assert ('content="noindex, follow"' in head) != indexed, path
        assert (f"<loc>{build.SITE_URL}/fr/{path}</loc>" in sitemap) == indexed, path
        assert (f'hreflang="fr" href="{build.SITE_URL}/fr/{path}"' in head) == indexed, path
