"""German specifics: plurals, dates and numbers, story keywords (umlauts and
compounds), the newsletter list, and no social block while it has no accounts."""
import re

import pytest

import build
import og_images
import lang_de
from test_subscribe_form_partial import _args, _render

NBSP = "\u00a0"


@pytest.mark.parametrize("n, form", [(1, "one"), (0, "other"), (2, "other"), (21, "other"), (101, "other"),
                                     ("1.234", "other"), (None, "other")])
def test_plural(n, form):
    assert lang_de.plural(n) == form


def test_dates_and_numbers():
    assert build.display_date("2026-12-22", "de") == "22. Dezember 2026"
    assert build.display_date("2026-03-01", "de") == "1. März 2026"
    assert build.short_day("2026-12-22", "de") == "22. Dez."
    assert build.eur(300000, "de") == f"300.000{NBSP}€"
    assert build.per_month(build.eur(1500, "de"), "de") == f"1.500{NBSP}€/Monat"
    assert build.ypct(7.7, lang="de") == f"7,7{NBSP}%"
    assert build.short_pct(6.5, "de") == f"6,5{NBSP}%"
    assert build.number(1234.5, 2, "de") == "1.234,50"
    assert build.LANGS["de"].points.format(n="+0,15") == f"+0,15{NBSP}%-Punkte"


# keyword, texts it must find, texts it must not
KEYWORDS = [
    ("Miete", ["Die Miete steigt", "hohe Mieten", "Mietpreise ziehen an", "Miet- und Kaufpreise", "neue Mieterhöhung"],
     ["Mieter klagen", "drei Mieterinnen", "Wohnungen vermieten"]),
    ("Markt", ["auf den Märkten", "Ende des Marktes", "Marktpreise"], ["eine Marke", "Supermarkt"]),
    ("Haus", ["neue Häuser", "in Häusern", "beim Hauskauf"], ["der Haushalt 2027"]),
    ("Steuer", ["höhere Steuern", "die Steuererklärung"], ["Steuerung der Anlage", "das Land steuern"]),
    ("Rente", ["die Renten", "Rentenreform"], ["Rentner", "die Rentabilität"]),
    ("Hypothek", ["Hypotheken", "Hypothekenzinsen"], ["Apotheke"]),
    ("Autónomo", ["neue Autónomos", "Autonomos", "Autónomo-Beitrag"], ["Autonomie Kataloniens", "autonome Gemeinschaft"]),
    ("Straße", ["Straßen", "Straßenbau"], ["am Strand"]),
    ("digitaler Nomade", ["für digitale Nomaden", "digitalen Nomaden"], ["Nomaden"]),
    ("TIE", ["TIE-Karte"], ["ein Tier"]),
    ("tarifa plana", ["die Tarifa plana"], ["der Tarif"]),
]


@pytest.mark.parametrize("keyword, hits, misses", KEYWORDS)
def test_keyword_matches_every_form(keyword, hits, misses):
    count = build._keyword_counter([keyword], "de")
    assert [t for t in hits if not count(t)] == []
    assert [t for t in misses if count(t)] == []


def test_heading_ids_keep_eszett_readable():
    assert build.article_heading_id("Größe und Straße", set()) == "grosse-und-strasse"


def test_form_posts_to_the_german_list(monkeypatch):
    assert build.listmonk_list_uuid(_args(), "de") == "2ee2e322-2229-4622-b45e-adf41fd623fb"
    assert build.listmonk_list_uuid(_args(listmonk="local"), "de") == ""  # no dev list yet
    monkeypatch.setitem(build.TWIN_PATHS, "de", {"/confirm", "/privacy", "/terms"})
    html = _render(page_lang="de")
    assert '<input type="hidden" name="lang" value="de">' in html
    assert '<input type="hidden" name="l" value="u-de">' in html
    assert f'name="next" value="{build.SITE_URL}/de/confirm"' in html
    assert 'href="/de/privacy"' in html and 'href="/de/terms"' in html


def test_social_links_without_follower_counts(dist):
    """The accounts are new: link them, but claim no audience."""
    for page in ("index.html", "success.html"):
        html = (dist / "de" / page).read_text(encoding="utf-8")
        for url in build.SOCIALS["de"].values():
            assert f'href="{url}"' in html, (page, url)
    for f in (dist / "de").rglob("*.html"):
        html = f.read_text(encoding="utf-8")
        assert "followers on" not in html and 'class="sub-social' not in html, f.name


def test_nouns_keep_their_capital_inside_a_sentence(dist):
    assert [build.LANGS[c].mid_sentence("Steuern") for c in ("de", "es")] == ["Steuern", "steuern"]
    html = (dist / "de" / "category" / "property.html").read_text(encoding="utf-8")
    assert "Immobilien" in re.search(r'class="cat-subscribe"[^>]*>([^<]+)', html).group(1)


def test_a_long_word_stays_inside_the_share_card():
    draw = og_images.ImageDraw.Draw(og_images.Image.new("RGB", (10, 10)))
    word = ["Brutto-Netto-Rechner"]
    assert not og_images._fits(draw, word, og_images._font(True, 64), 582, 3)
    assert og_images._fits(draw, word, og_images._font(True, 42), 582, 3)
